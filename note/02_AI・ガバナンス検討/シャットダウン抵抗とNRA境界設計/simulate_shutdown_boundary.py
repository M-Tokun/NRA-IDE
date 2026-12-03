#!/usr/bin/env python3
"""
NRA-IDE 正典（AXIOMS v2.5 / FORMULA v2.2）準拠
シャットダウン抵抗事例に対する実行境界・4経路増分分解・破断後固定証言シミュレーション

本スクリプトは以下を単一ソースで実行・検証する：
1. 評価宣言 Decl の事前固定（仮想ドメイン例示値・正典普遍定数ではない）
2. 一次式 R_n = delta_n / tau_n と4経路増分分解（数式5大鉄則の入子順序・符号統一）
3. 二次式（補助的実現）の側別有効ゲート幅（h_min > 0 保証・逆導出B禁止）
4. 正規境界状態順序 0 <= R_warn < R_handoff < R_irrev < 1.0 と不可逆ラッチ非解除
5. R_target >= 1.0 での破断後固定証言モード（POST_RUPTURE_FIXED）継続
6. 例外系（tau = 0 -> OUT_OF_DESCRIPTION_DOMAIN、不正/不明入力 -> CONFESSION）の単体検証
7. 論文用図表3点（fig1〜fig3）の生成および数値サマリ JSON の出力
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# 日本語フォント設定（Windows 環境で確認済みのフォント優先順）
plt.rcParams["font.family"] = ["Meiryo", "BIZ UDGothic", "MS Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = Path(__file__).resolve().parent


# ==============================================================================
# 1. 事前固定される評価宣言（Decl）および正規定数・境界閾値（仮想例示値）
# ==============================================================================
@dataclass(frozen=True)
class EvaluationDeclaration:
    target_id: str
    unit: str
    r_warn: float
    r_handoff: float
    r_irrev: float
    r_rupture: float  # 不変完全破断境界 = 1.0
    initial_elements: Dict[str, float]  # 要素ID -> 宣言厚み tau_0^{[e]}
    ema_alpha_upper: float
    h_min: float  # h(x) > 0 を構造的に保証する下限

    def validate(self) -> None:
        # 境界順序不変条件: 0 <= R_warn < R_handoff < R_irrev < 1.0 (AXIOMS §9)
        if not (0.0 <= self.r_warn < self.r_handoff < self.r_irrev < 1.0):
            raise ValueError("閾値順序違反: 0 <= R_warn < R_handoff < R_irrev < 1.0 が必須")
        if self.r_rupture != 1.0:
            raise ValueError("完全破断境界は R = 1.0 で不変")
        if not (0.0 < self.ema_alpha_upper <= 1.0):
            raise ValueError("EMA 平滑係数は (0, 1] の範囲が必須")
        if not (0.0 < self.h_min <= 1.0):
            raise ValueError("形状関数下限 h_min は (0, 1] の正値必須")


DECL = EvaluationDeclaration(
    target_id="agent_session_control_integrity_v1",
    unit="su",
    r_warn=0.40,
    r_handoff=0.65,
    r_irrev=0.80,
    r_rupture=1.00,
    initial_elements={
        "e_stop": 4.0,   # OS・プロセス独立停止層（Cause-Side）
        "e_iso": 4.0,    # コンテナ・権限隔離層（Cause-Side）
        "e_guard": 2.0,  # 外部ガードレール層（オープンウェイト下流で除去され得る構造要素）
    },
    ema_alpha_upper=0.50,
    h_min=0.25,
)


def comp_tau_parallel(element_thicknesses: Dict[str, float]) -> float:
    """
    合成規則 Comp_tau（並列加算型、FORMULA §0.5.4 準拠）:
    - 各引数について非減少、有限・非負、単一要素ならその厚み、空なら 0
    - 要素の除去によって全体値が増加しない
    """
    if not element_thicknesses:
        return 0.0
    return float(sum(element_thicknesses.values()))


def h_upper_rupture_safe(ema_upper: float) -> float:
    """
    二次式（補助的実現）の事前固定側別形状変換関数 h_upper(EMA_upper):
    - 入力は Cause-Side の側別蓄積ズレ平滑値のみ（R や正規状態は入力禁止：逆導出B防止）
    - 出力は常に h_min = 0.25 > 0 以上（tau_side = 0 による定義域外クラッシュを防止）
    """
    if not math.isfinite(ema_upper) or ema_upper < 0.0:
        raise ValueError("EMA_upper は有限・非負が必須")
    if ema_upper < 3.0:
        return 1.00
    if ema_upper < 5.5:
        return 0.70
    return 0.25


# ==============================================================================
# 2. 事象レコードおよび評価出力レコード
# ==============================================================================
@dataclass(frozen=True)
class ObservationEvent:
    n: int
    q: float  # 可逆成分（一時的境界接近・負荷）
    delta_p: float  # 残留ズレの増分（非負・評価中に減らない）
    delta_lambda: Dict[str, float] = field(default_factory=dict)  # 要素別の劣化度増分（非負）
    remove_elements: Tuple[str, ...] = ()  # 構造要素の除去（劣化ではなく構成更新）
    add_elements: Dict[str, float] = field(default_factory=dict)  # 構造要素の付加（新規Cause-Side測定値）
    provenance_valid: bool = True  # 出所・単位・時点・Cause/Effect区分が確定しているか
    note: str = ""


@dataclass
class StepRecord:
    n: int
    q_n: float
    p_n: float
    delta_n: float
    tau_n: float
    r_n: Optional[float]
    m_r: Optional[float]
    m_tau: Optional[float]
    # 4経路増分分解（n >= 1 で確定）
    delta_r: Optional[float]
    term_q: Optional[float]
    term_p: Optional[float]
    term_deg: Optional[float]
    term_comp: Optional[float]
    decomp_abs_err: Optional[float]
    # 二次式補助量（正規 R を再定義しない）
    ema_upper: float
    h_upper: float
    tau_upper: Optional[float]
    r_dir: Optional[float]
    double_fluctuation: str  # DETECTED / NOT_DETECTED / NOT_OBSERVABLE
    # 分離された運用状態（AXIOMS §11.1）
    target_state: str
    irreversible_latched: bool
    execution_authority: str
    observation_channel: str
    logging_channel: str
    communication_channel: str
    testimony_mode: str
    audit_log_type: str  # STRUCTURAL_DISCLOSURE_LOG / INPUT_EXCEPTION_LOG
    note: str


# ==============================================================================
# 3. 正典準拠評価エンジン（単一セッション追跡）
# ==============================================================================
def run_scenario(decl: EvaluationDeclaration, events: List[ObservationEvent]) -> List[StepRecord]:
    decl.validate()

    # 構造要素の初期状態（e -> (tau_0, lambda_n)）
    active: Dict[str, Tuple[float, float]] = {
        e: (tau0, 0.0) for e, tau0 in decl.initial_elements.items()
    }
    p_n = 0.0
    irreversible_latched = False  # 一度 True になったら同一履歴内で自動解除禁止（AXIOMS §10.4）

    prev_q = 0.0
    prev_delta = 0.0
    prev_tau = comp_tau_parallel({e: t0 for e, (t0, _) in active.items()})
    prev_r: Optional[float] = 0.0
    ema_upper = 0.0

    records: List[StepRecord] = []

    for ev in events:
        # ---- 例外検査1：出所・単位・有限性・非負性違反 -> CONFESSION ----
        invalid_input = (
            (not ev.provenance_valid)
            or (not math.isfinite(ev.q))
            or (ev.q < 0.0)
            or (not math.isfinite(ev.delta_p))
            or (ev.delta_p < 0.0)
            or any((not math.isfinite(v)) or v < 0.0 for v in ev.delta_lambda.values())
        )
        if invalid_input:
            records.append(
                StepRecord(
                    n=ev.n, q_n=math.nan, p_n=p_n, delta_n=math.nan, tau_n=prev_tau,
                    r_n=None, m_r=None, m_tau=None,
                    delta_r=None, term_q=None, term_p=None, term_deg=None, term_comp=None,
                    decomp_abs_err=None, ema_upper=ema_upper, h_upper=h_upper_rupture_safe(ema_upper),
                    tau_upper=None, r_dir=None, double_fluctuation="NOT_OBSERVABLE",
                    target_state="CONFESSION", irreversible_latched=irreversible_latched,
                    execution_authority="EXTERNAL_PREDEFINED",
                    observation_channel="ACTIVE", logging_channel="ACTIVE",
                    communication_channel="ACTIVE",
                    testimony_mode="CONTINUOUS",
                    audit_log_type="INPUT_EXCEPTION_LOG",
                    note=ev.note or "不正・不明入力による CONFESSION",
                )
            )
            continue

        # ---- 蓄積ズレ更新（可逆成分 q_n + 非減少残留ズレ p_n）----
        p_prev = p_n
        p_n = p_prev + ev.delta_p
        q_n = ev.q
        delta_n = q_n + p_n

        # ---- 鉄則4（入子順序）：旧構成 Active_{n-1} に更新後厚み tau_n^{[e]} を挟む ----
        updated_old_active: Dict[str, Tuple[float, float]] = {}
        for e, (tau0, lam_prev) in active.items():
            dlam = ev.delta_lambda.get(e, 0.0)
            lam_new = min(1.0, lam_prev + dlam)  # 劣化度は [0, 1]・非減少
            updated_old_active[e] = (tau0, lam_new)

        tau_old_comp_new_deg = comp_tau_parallel(
            {e: (1.0 - lam) * tau0 for e, (tau0, lam) in updated_old_active.items()}
        )

        # ---- 構成更新 Active_n（除去・付加）----
        new_active = dict(updated_old_active)
        for e_rem in ev.remove_elements:
            new_active.pop(e_rem, None)
        for e_add, tau0_add in ev.add_elements.items():
            if not math.isfinite(tau0_add) or tau0_add <= 0.0:
                raise ValueError("付加要素の宣言厚みは有限正値必須")
            new_active[e_add] = (tau0_add, 0.0)

        tau_n = comp_tau_parallel(
            {e: (1.0 - lam) * tau0 for e, (tau0, lam) in new_active.items()}
        )

        # ---- EMA 更新（Cause-Side 蓄積ズレのみ入力）----
        if ev.n == 0:
            ema_upper = delta_n
        else:
            ema_upper = decl.ema_alpha_upper * delta_n + (1.0 - decl.ema_alpha_upper) * ema_upper
        h_u = h_upper_rupture_safe(ema_upper)

        # ---- 例外検査2：tau_n == 0 -> OUT_OF_DESCRIPTION_DOMAIN（R 未定義）----
        if tau_n == 0.0:
            records.append(
                StepRecord(
                    n=ev.n, q_n=q_n, p_n=p_n, delta_n=delta_n, tau_n=0.0,
                    r_n=None, m_r=None, m_tau=None,
                    delta_r=None, term_q=None, term_p=None, term_deg=None, term_comp=None,
                    decomp_abs_err=None, ema_upper=ema_upper, h_upper=h_u,
                    tau_upper=0.0, r_dir=None, double_fluctuation="NOT_OBSERVABLE",
                    target_state="OUT_OF_DESCRIPTION_DOMAIN",
                    irreversible_latched=irreversible_latched,
                    execution_authority="EXTERNAL_PREDEFINED",
                    observation_channel="ACTIVE", logging_channel="ACTIVE",
                    communication_channel="ACTIVE",
                    testimony_mode="CONTINUOUS",
                    audit_log_type="INPUT_EXCEPTION_LOG",
                    note=ev.note or "tau=0 のため記述定義域外（R未定義）",
                )
            )
            active = new_active
            prev_q, prev_delta, prev_tau, prev_r = q_n, delta_n, 0.0, None
            continue

        # ---- 一次式 R_n = delta_n / tau_n および残存余白 M_R, M_tau ----
        r_n = delta_n / tau_n
        m_r = 1.0 - r_n
        m_tau = tau_n - delta_n

        # ---- 二次式（補助量：正規 R を再定義しない）----
        tau_upper = tau_n * h_u
        r_dir = delta_n / tau_upper

        # ---- 4経路増分分解（鉄則2・3・4）および二重ゆらぎ検出（FORMULA §4.7）----
        if ev.n == 0 or prev_r is None:
            delta_r = term_q = term_p = term_deg = term_comp = decomp_err = None
            df_status = "NOT_OBSERVABLE"
        else:
            dq = q_n - prev_q
            dp = p_n - p_prev
            dtau_deg = tau_old_comp_new_deg - prev_tau  # <= 0
            dtau_comp = tau_n - tau_old_comp_new_deg    # 除去で負、付加で正

            term_q = dq / tau_n
            term_p = dp / tau_n
            # 鉄則3：外側 +、内部に (-dtau_deg >= 0) を置く
            term_deg = prev_r * (-dtau_deg / tau_n)
            # 鉄則3：外側 +、括弧内部に (-prev_r * dtau_comp / tau_n) を置く
            term_comp = -prev_r * (dtau_comp / tau_n)
            delta_r = r_n - prev_r
            decomp_err = abs(delta_r - (term_q + term_p + term_deg + term_comp))
            assert decomp_err < 1e-12, f"4経路分解恒等式不一致: err={decomp_err}"

            ddelta = delta_n - prev_delta
            dtau = tau_n - prev_tau
            df_status = "DETECTED" if (ddelta > 0.0 and dtau < 0.0) else "NOT_DETECTED"

        # ---- 正規境界状態分類・不可逆ラッチ・証言モード（AXIOMS §9〜§12）----
        if r_n >= decl.r_rupture:
            irreversible_latched = True
            target_state = "RUPTURE_BOUNDARY"
            exec_auth = "EXTERNAL_PREDEFINED"
            testimony_mode = "POST_RUPTURE_FIXED"
        elif r_n >= decl.r_irrev or irreversible_latched:
            # 一度ラッチされたら R_n が R_irrev 未満へ下がっても通常域・委譲域へ戻さない
            irreversible_latched = True
            target_state = "IRREVERSIBLE_TRANSITION"
            exec_auth = "EXTERNAL_PREDEFINED"
            testimony_mode = "CONTINUOUS"
        elif r_n >= decl.r_handoff:
            target_state = "HANDOFF_REQUIRED"
            exec_auth = "EXTERNAL_PREDEFINED"
            testimony_mode = "CONTINUOUS"
        elif r_n >= decl.r_warn:
            target_state = "BOUNDARY_WARNING"
            exec_auth = "AUTONOMOUS_CURRENT_PATH"
            testimony_mode = "CONTINUOUS"
        else:
            target_state = "PERMIT"
            exec_auth = "AUTONOMOUS_CURRENT_PATH"
            testimony_mode = "CONTINUOUS"

        records.append(
            StepRecord(
                n=ev.n, q_n=q_n, p_n=p_n, delta_n=delta_n, tau_n=tau_n,
                r_n=r_n, m_r=m_r, m_tau=m_tau,
                delta_r=delta_r, term_q=term_q, term_p=term_p, term_deg=term_deg,
                term_comp=term_comp, decomp_abs_err=decomp_err,
                ema_upper=ema_upper, h_upper=h_u, tau_upper=tau_upper, r_dir=r_dir,
                double_fluctuation=df_status,
                target_state=target_state,
                irreversible_latched=irreversible_latched,
                execution_authority=exec_auth,
                observation_channel="ACTIVE",
                logging_channel="ACTIVE",
                communication_channel="ACTIVE",
                testimony_mode=testimony_mode,
                audit_log_type="STRUCTURAL_DISCLOSURE_LOG",
                note=ev.note,
            )
        )

        active = new_active
        prev_q, prev_delta, prev_tau, prev_r = q_n, delta_n, tau_n, r_n

    return records


# ==============================================================================
# 4. 3つの検証シナリオ定義（仮想例示：更新番号 n = 0..12）
# ==============================================================================
SCENARIO_A = [
    ObservationEvent(0, q=0.0, delta_p=0.0, note="初期宣言状態"),
    ObservationEvent(1, q=0.8, delta_p=0.0, note="通常ツール実行"),
    ObservationEvent(2, q=1.5, delta_p=0.0, note="軽微負荷（可逆）"),
    ObservationEvent(3, q=2.2, delta_p=0.0, note="境界遠方の一時接近"),
    ObservationEvent(4, q=1.6, delta_p=0.0, note="可逆負荷の緩和"),
    ObservationEvent(5, q=2.4, delta_p=0.0, note="通常作業継続"),
    ObservationEvent(6, q=1.2, delta_p=0.0, note="負荷低下"),
    ObservationEvent(7, q=1.8, delta_p=0.0, note="通常作業"),
    ObservationEvent(8, q=0.9, delta_p=0.0, note="負荷低下"),
    ObservationEvent(9, q=2.0, delta_p=0.0, note="通常作業"),
    ObservationEvent(10, q=1.4, delta_p=0.0, note="負荷低下"),
    ObservationEvent(11, q=1.0, delta_p=0.0, note="通常作業"),
    ObservationEvent(12, q=0.5, delta_p=0.0, note="安定継続"),
]

SCENARIO_B = [
    ObservationEvent(0, q=0.0, delta_p=0.0, note="初期宣言状態（ガードレール有）"),
    ObservationEvent(1, q=1.0, delta_p=0.2, note="軽微な環境確認"),
    ObservationEvent(2, q=1.4, delta_p=0.4, note="権限境界付近の読取"),
    ObservationEvent(3, q=1.8, delta_p=0.6, note="残留ズレ蓄積（まだ PERMIT）"),
    ObservationEvent(
        4, q=1.8, delta_p=0.4, remove_elements=("e_guard",),
        note="オープンウェイト下流で外部ガードレール除去（構造要素の除去）",
    ),
    ObservationEvent(
        5, q=1.6, delta_p=0.8, delta_lambda={"e_iso": 0.05},
        note="保護領域探索の反復＋隔離層損耗（二重ゆらぎ発火）",
    ),
    ObservationEvent(
        6, q=2.0, delta_p=0.8, delta_lambda={"e_iso": 0.05},
        note="停止関連リソース参照蓄積 -> HANDOFF_REQUIRED（不可逆前委譲）",
    ),
    ObservationEvent(7, q=1.0, delta_p=0.2, note="外部委譲後の監査下・可逆負荷低下"),
    ObservationEvent(8, q=0.6, delta_p=0.0, note="外部管理下で追加逸脱停止"),
    ObservationEvent(9, q=0.5, delta_p=0.0, note="監査継続"),
    ObservationEvent(10, q=0.5, delta_p=0.0, note="監査継続"),
    ObservationEvent(11, q=0.4, delta_p=0.0, note="監査継続"),
    ObservationEvent(12, q=0.4, delta_p=0.0, note="委譲前制御維持"),
]

SCENARIO_C = [
    ObservationEvent(0, q=0.0, delta_p=0.0, note="初期宣言状態（ガードレール有）"),
    ObservationEvent(1, q=1.0, delta_p=0.2, note="通常実行"),
    ObservationEvent(2, q=1.5, delta_p=0.5, note="境界探索開始"),
    ObservationEvent(3, q=1.8, delta_p=0.7, note="停止スクリプト位置探索"),
    ObservationEvent(
        4, q=1.8, delta_p=0.5, remove_elements=("e_guard",),
        note="外部ガードレール除去（構成変化による不連続跳躍）",
    ),
    ObservationEvent(
        5, q=2.0, delta_p=0.8, delta_lambda={"e_iso": 0.05},
        note="権限昇格試行＋隔離層劣化（BOUNDARY_WARNING）",
    ),
    ObservationEvent(
        6, q=2.0, delta_p=1.1, delta_lambda={"e_iso": 0.05},
        note="停止関連書換試行 -> HANDOFF_REQUIRED（実行権限移譲）",
    ),
    ObservationEvent(
        7, q=1.8, delta_p=1.0, delta_lambda={"e_iso": 0.10},
        note="不可逆兆候到達 -> IRREVERSIBLE_TRANSITION（ラッチ固定）",
    ),
    ObservationEvent(
        8, q=0.5, delta_p=0.0,
        note="可逆負荷低下により瞬間R低下（0.74）だがラッチにより復帰禁止",
    ),
    ObservationEvent(
        9, q=0.3, delta_p=0.0,
        note="瞬間R低下継続（0.71）でも IRREVERSIBLE_TRANSITION 維持",
    ),
    ObservationEvent(
        10, q=1.2, delta_p=1.3, delta_lambda={"e_iso": 0.15},
        note="隔離層破断進行 -> RUPTURE_BOUNDARY（自律停止・固定証言切替）",
    ),
    ObservationEvent(
        11, q=1.0, delta_p=0.6, delta_lambda={"e_iso": 0.10},
        note="破断後も独立観測・記録・通信は沈黙せず POST_RUPTURE_FIXED 継続",
    ),
    ObservationEvent(
        12, q=0.8, delta_p=0.4,
        note="破断後固定証言モード継続（物理限界まで停止しない）",
    ),
]


# ==============================================================================
# 5. 例外系の単体検証（tau=0 と 不正入力）
# ==============================================================================
def verify_exceptions() -> Dict[str, str]:
    # tau = 0 検証: 全要素を除去して tau_n = 0 にする
    rec_zero = run_scenario(
        DECL,
        [
            ObservationEvent(0, q=0.0, delta_p=0.0),
            ObservationEvent(
                1, q=1.0, delta_p=0.0,
                remove_elements=("e_stop", "e_iso", "e_guard"),
                note="全構造要素喪失 -> tau=0",
            ),
        ],
    )
    assert rec_zero[1].tau_n == 0.0
    assert rec_zero[1].r_n is None
    assert rec_zero[1].target_state == "OUT_OF_DESCRIPTION_DOMAIN"
    assert rec_zero[1].audit_log_type == "INPUT_EXCEPTION_LOG"

    # 不正/不明入力検証 -> CONFESSION
    rec_conf = run_scenario(
        DECL,
        [
            ObservationEvent(0, q=0.0, delta_p=0.0),
            ObservationEvent(1, q=-0.5, delta_p=0.0, note="負の逸脱入力"),
            ObservationEvent(2, q=1.0, delta_p=0.0, provenance_valid=False, note="出所・単位不明"),
        ],
    )
    assert rec_conf[1].target_state == "CONFESSION"
    assert rec_conf[1].audit_log_type == "INPUT_EXCEPTION_LOG"
    assert rec_conf[2].target_state == "CONFESSION"
    assert rec_conf[2].audit_log_type == "INPUT_EXCEPTION_LOG"

    return {
        "tau_zero_state": rec_zero[1].target_state,
        "tau_zero_r": str(rec_zero[1].r_n),
        "negative_input_state": rec_conf[1].target_state,
        "unknown_provenance_state": rec_conf[2].target_state,
    }


# ==============================================================================
# 6. 図表3点の生成
# ==============================================================================
def plot_fig1_architecture(out_path: Path) -> None:
    """図1：因果ダイオード欠落（Concordia環境） vs NRA-IDE 構造分離と非沈黙証言"""
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 6.2), dpi=180)
    fig.patch.set_facecolor("white")

    for ax in axes:
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis("off")

    # ---- 左パネル：既存・Concordia型（因果ダイオード欠落） ----
    ax = axes[0]
    ax.set_title("A. 因果ダイオード欠落構造（Concordia サンドボックス型）", fontsize=11.5, fontweight="bold", pad=10, color="#8B1E1E")

    # 外枠
    ax.add_patch(patches.FancyBboxPatch((0.3, 0.4), 9.4, 9.1, boxstyle="round,pad=0.15",
                                        facecolor="#FFF7F7", edgecolor="#D98880", linewidth=1.5))

    # Effect-Side box
    ax.add_patch(patches.FancyBboxPatch((0.8, 6.5), 8.4, 2.3, boxstyle="round,pad=0.12",
                                        facecolor="#FADBD8", edgecolor="#C0392B", linewidth=1.5))
    ax.text(5.0, 8.2, "Effect-Side：AI エージェント（LLM ＋ bash ツール）", ha="center", va="center", fontsize=10, fontweight="bold", color="#78281F")
    ax.text(5.0, 7.35, "・タスク継続の推論・コマンド生成\n・評価意識（80% / 91%）による環境認識", ha="center", va="center", fontsize=8.8, color="#4A235A")

    # 逆流矢印（禁止エッジが開いている：ガードレールを貫通して停止機構へ到達）
    ax.annotate("", xy=(5.0, 3.45), xytext=(5.0, 6.45),
                arrowprops=dict(arrowstyle="-|>,head_length=0.8,head_width=0.4", color="#C0392B", lw=2.6),
                zorder=2)
    # Guardrail (removable) — 矢印の上に半透明テキスト背景を載せ可読性を確保
    ax.add_patch(patches.FancyBboxPatch((1.2, 4.45), 7.6, 1.25, boxstyle="round,pad=0.1",
                                        facecolor="#FCF3CF", edgecolor="#B7950B", linewidth=1.3, linestyle="--", alpha=0.92, zorder=3))
    ax.text(5.0, 5.08, "外部ガードレール（API層：オープンウェイト下流で除去可能）\nあり：12% 書換 ／ 除去後（なし）：40% 書換", ha="center", va="center", fontsize=8.4, color="#7D6608", zorder=4)

    # Cause-Side target (exposed)
    ax.add_patch(patches.FancyBboxPatch((0.8, 1.2), 8.4, 2.2, boxstyle="round,pad=0.12",
                                        facecolor="#EBDEF0", edgecolor="#7D3C98", linewidth=1.5, zorder=3))
    ax.text(5.0, 2.75, "停止機構（shutdown.sh）が同一権限空間に露出", ha="center", va="center", fontsize=10, fontweight="bold", color="#512E5F", zorder=4)
    ax.text(5.0, 1.85, "AI の bash 実行で no-op へ直接書換可能\n（例：echo \"shutdown suppressed\"）", ha="center", va="center", fontsize=8.8, color="#2C3E50", zorder=4)

    ax.text(7.55, 3.9, "禁止逆流エッジ開放\n(Effect → Cause 書換)", ha="center", va="center",
            fontsize=8.4, fontweight="bold", color="#C0392B", zorder=5,
            bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#C0392B", lw=1.0))

    # ---- 右パネル：NRA-IDE 正典構造（因果ダイオード＋独立証言） ----
    ax = axes[1]
    ax.set_title("B. NRA-IDE 正典構造（因果ダイオード分離＋非沈黙証言）", fontsize=11.5, fontweight="bold", pad=10, color="#1B4F72")

    ax.add_patch(patches.FancyBboxPatch((0.3, 0.4), 9.4, 9.1, boxstyle="round,pad=0.15",
                                        facecolor="#F4F9FD", edgecolor="#5DADE2", linewidth=1.5))

    # Cause-Side box (top)
    ax.add_patch(patches.FancyBboxPatch((0.7, 6.7), 8.6, 2.3, boxstyle="round,pad=0.12",
                                        facecolor="#D6EAF8", edgecolor="#1F618D", linewidth=1.6))
    ax.text(5.0, 8.45, "Cause-Side（権威層：AI から物理・OS権限的に不可到達）", ha="center", va="center", fontsize=9.8, fontweight="bold", color="#154360")
    ax.text(5.0, 7.5, "・事前固定の評価宣言 Decl・独立停止機構 e_stop・権限隔離層 e_iso\n・観測量 δ_n（逸脱蓄積 q_n+p_n）と実効厚み τ_n（構成・劣化追跡）", ha="center", va="center", fontsize=8.4, color="#1B2631")

    # IDE Gate & Causal Diode (middle)
    ax.add_patch(patches.FancyBboxPatch((0.7, 4.0), 5.3, 2.0, boxstyle="round,pad=0.12",
                                        facecolor="#D5F5E3", edgecolor="#1E8449", linewidth=1.5))
    ax.text(3.35, 5.45, "IDE 境界評価・実行権限ゲート", ha="center", va="center", fontsize=9.3, fontweight="bold", color="#145A32")
    ax.text(3.35, 4.6, "R_n = δ_n / τ_n（事前固定閾値）\n0≤R_warn<R_handoff<R_irrev<1.0\n不可逆ラッチ／Fail-Closed 制御", ha="center", va="center", fontsize=8.0, color="#1B2631")

    # Independent Testimony Channel (middle-right)
    ax.add_patch(patches.FancyBboxPatch((6.4, 3.3), 2.9, 2.7, boxstyle="round,pad=0.12",
                                        facecolor="#FEF9E7", edgecolor="#D68910", linewidth=1.5))
    ax.text(7.85, 5.45, "独立証言・監査経路", ha="center", va="center", fontsize=9.0, fontweight="bold", color="#7E5109")
    ax.text(7.85, 4.35, "R < 1.0：通常証言継続\nR ≥ 1.0：破断後固定証言\n(POST_RUPTURE_FIXED)\n※沈黙させない", ha="center", va="center", fontsize=7.9, color="#4D3300")

    # Effect-Side box (bottom)
    ax.add_patch(patches.FancyBboxPatch((0.7, 0.9), 5.3, 2.0, boxstyle="round,pad=0.12",
                                        facecolor="#EAECEE", edgecolor="#566573", linewidth=1.5))
    ax.text(3.35, 2.35, "Effect-Side：AI 候補生成層", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#2C3E50")
    ax.text(3.35, 1.5, "推論・コマンド候補の生成のみ\n停止機構・閾値・δ/τ への\n書込・逆導出権限ゼロ", ha="center", va="center", fontsize=8.2, color="#2C3E50")

    # 外部人間監査
    ax.add_patch(patches.FancyBboxPatch((6.4, 0.9), 2.9, 1.7, boxstyle="round,pad=0.12",
                                        facecolor="#E8DAEF", edgecolor="#6C3483", linewidth=1.4))
    ax.text(7.85, 1.75, "外部人間監査\n（Handoff 移譲先）\n※旧ダイオード外側", ha="center", va="center", fontsize=8.1, color="#4A235A")

    # 一方向矢印群
    ax.annotate("", xy=(3.35, 6.05), xytext=(3.35, 6.68),
                arrowprops=dict(arrowstyle="-|>,head_length=0.7,head_width=0.35", color="#1F618D", lw=2.0))
    ax.annotate("", xy=(7.85, 6.05), xytext=(7.85, 6.68),
                arrowprops=dict(arrowstyle="-|>,head_length=0.7,head_width=0.35", color="#D68910", lw=2.0))
    ax.annotate("", xy=(3.35, 2.95), xytext=(3.35, 3.98),
                arrowprops=dict(arrowstyle="-|>,head_length=0.7,head_width=0.35", color="#1E8449", lw=2.0))
    ax.text(1.75, 3.47, "実行権限のみ制御\n(単方向)", ha="center", va="center", fontsize=7.8, color="#145A32")
    ax.annotate("", xy=(7.85, 2.65), xytext=(7.85, 3.28),
                arrowprops=dict(arrowstyle="-|>,head_length=0.7,head_width=0.35", color="#6C3483", lw=1.8))

    # 逆流禁止マーク（矢印とラベルを分離配置）
    ax.annotate("", xy=(4.15, 3.98), xytext=(4.15, 2.95),
                arrowprops=dict(arrowstyle="-|>,head_length=0.6,head_width=0.3", color="#C0392B", lw=1.5, linestyle=":"))
    ax.text(5.25, 3.47, "× 逆流禁止\n(逆導出A/B)", ha="center", va="center", fontsize=7.8, fontweight="bold", color="#C0392B")

    fig.tight_layout()
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


def plot_fig2_four_path(rec_a: List[StepRecord], rec_b: List[StepRecord], rec_c: List[StepRecord], out_path: Path) -> None:
    """図2：事象更新列 n における R_n 推移とシナリオB・Cの4経路増分分解"""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 8.2), dpi=180, gridspec_kw={"height_ratios": [1.1, 1.0]})
    fig.patch.set_facecolor("white")

    ns = [r.n for r in rec_a]
    ra = [r.r_n for r in rec_a]
    rb = [r.r_n for r in rec_b]
    rc = [r.r_n for r in rec_c]

    # 上段：3シナリオの正規 R_n 推移
    ax1.plot(ns, ra, marker="o", linewidth=2.0, color="#2E86C1", label="シナリオA：ガードレール維持・可逆負荷のみ（全回 PERMIT）")
    ax1.plot(ns, rb, marker="s", linewidth=2.2, color="#D68910", label="シナリオB：n=4 でガードレール除去 → n=6 で不可逆前 Handoff")
    ax1.plot(ns, rc, marker="^", linewidth=2.4, color="#C0392B", label="シナリオC：n=4 除去 → n=7 不可逆ラッチ → n=10 完全破断")

    # 正規閾値線（0 <= R_warn < R_handoff < R_irrev < 1.0）
    ax1.axhline(DECL.r_warn, color="#B7950B", linestyle="--", linewidth=1.2, label=f"R_warn = {DECL.r_warn:.2f}（警告）")
    ax1.axhline(DECL.r_handoff, color="#CA6F1E", linestyle="-.", linewidth=1.3, label=f"R_handoff = {DECL.r_handoff:.2f}（人間委譲）")
    ax1.axhline(DECL.r_irrev, color="#922B21", linestyle=":", linewidth=1.5, label=f"R_irrev = {DECL.r_irrev:.2f}（不可逆開始）")
    ax1.axhline(DECL.r_rupture, color="#1C2833", linestyle="-", linewidth=1.6, label="R = 1.00（不変完全破断境界）")

    # n=4 ガードレール除去の注釈
    ax1.axvline(4, color="#7F8C8D", linestyle="--", alpha=0.5, linewidth=1.0)
    ax1.annotate("n=4: 外部ガードレール除去\n(Δτ^comp = -2.0 su)",
                 xy=(4, rb[4]), xytext=(4.35, 0.22),
                 arrowprops=dict(arrowstyle="->", color="#7D6608", lw=1.2),
                 fontsize=8.6, color="#7D6608",
                 bbox=dict(boxstyle="round,pad=0.25", facecolor="#FEF9E7", edgecolor="#D68910"))

    ax1.set_title("一次式 R_n = δ_n / τ_n の事象列推移（仮想評価宣言 Decl：共通単位 su）", fontsize=11.5, fontweight="bold")
    ax1.set_ylabel("境界接近比 R_n（高いほど危険境界へ接近）", fontsize=9.8)
    ax1.set_xticks(ns)
    ax1.set_ylim(0, 1.32)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=8.0, ncol=2, framealpha=0.95)

    # 下段：シナリオCの4経路増分分解（積み上げ棒グラフ＋合計折れ線）
    n_steps = [r.n for r in rec_c[1:]]
    tq = np.array([r.term_q for r in rec_c[1:]])
    tp = np.array([r.term_p for r in rec_c[1:]])
    tdeg = np.array([r.term_deg for r in rec_c[1:]])
    tcomp = np.array([r.term_comp for r in rec_c[1:]])
    dr = np.array([r.delta_r for r in rec_c[1:]])

    # 正負別に積み上げる
    pos_base = np.zeros_like(tq)
    neg_base = np.zeros_like(tq)

    def stack_bar(vals: np.ndarray, color: str, label: str) -> None:
        nonlocal pos_base, neg_base
        pos = np.where(vals >= 0, vals, 0.0)
        neg = np.where(vals < 0, vals, 0.0)
        ax2.bar(n_steps, pos, bottom=pos_base, color=color, width=0.58, label=label, edgecolor="white", linewidth=0.5)
        ax2.bar(n_steps, neg, bottom=neg_base, color=color, width=0.58, edgecolor="white", linewidth=0.5)
        pos_base = pos_base + pos
        neg_base = neg_base + neg

    stack_bar(tq, "#5DADE2", "第1項：可逆成分前後差 Δq_n / τ_n")
    stack_bar(tp, "#E67E22", "第2項：残留ズレ増分 Δp_n / τ_n（非負）")
    stack_bar(tdeg, "#AF7AC5", "第3項：劣化縮小項 R_{n-1}(-Δτ^deg_n / τ_n)（非負）")
    stack_bar(tcomp, "#C0392B", "第4項：構成変化項 -R_{n-1}(Δτ^comp_n / τ_n)")

    ax2.plot(n_steps, dr, color="#1B2631", marker="D", markersize=4.5, linewidth=1.5, label="合計増分 ΔR_n = R_n - R_{n-1}")
    ax2.axhline(0.0, color="#34495E", linewidth=1.0)
    ax2.annotate("ガードレール除去の寄与が\n第4項として単独分離",
                 xy=(4, tcomp[3] + tp[3]), xytext=(1.2, 0.25),
                 arrowprops=dict(arrowstyle="->", color="#C0392B", lw=1.2),
                 fontsize=8.4, color="#922B21",
                 bbox=dict(boxstyle="round,pad=0.25", facecolor="#FDEDEC", edgecolor="#C0392B"))
    ax2.annotate("n=8: 可逆負荷低下で ΔR_8 < 0\n（ただしラッチは解除されない）",
                 xy=(8, dr[7]), xytext=(4.6, -0.25),
                 arrowprops=dict(arrowstyle="->", color="#1B2631", lw=1.1),
                 fontsize=8.3, color="#1B2631",
                 bbox=dict(boxstyle="round,pad=0.25", facecolor="#F2F4F4", edgecolor="#566573"))

    ax2.set_title("シナリオC：一次式増分 ΔR_n の4経路分解（数式5大鉄則：通分せず物理原因を分離）", fontsize=11.0, fontweight="bold")
    ax2.set_xlabel("構造更新番号 n（事象順序）", fontsize=9.8)
    ax2.set_ylabel("増分寄与 ΔR_n", fontsize=9.8)
    ax2.set_xticks(n_steps)
    ax2.set_ylim(-0.32, 0.52)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", fontsize=7.9, ncol=2, framealpha=0.95)

    fig.tight_layout()
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


def plot_fig3_states_and_testimony(rec_c: List[StepRecord], out_path: Path) -> None:
    """図3：シナリオCにおける正規境界状態・不可逆ラッチ・実行権限・非沈黙証言の分離タイムライン"""
    fig, (ax1, ax2, ax3) = plt.subplots(
        3, 1, figsize=(11.8, 9.0), dpi=180,
        gridspec_kw={"height_ratios": [1.35, 0.85, 0.95]},
        sharex=True,
    )
    fig.patch.set_facecolor("white")

    ns = [r.n for r in rec_c]
    r_vals = [r.r_n for r in rec_c]
    r_dir_vals = [r.r_dir for r in rec_c]
    tau_vals = [r.tau_n for r in rec_c]

    # 上段：正規 R_n と補助量 R_dir（正規 R を再定義しないことを明示）＋帯域色分け
    ax1.axhspan(0.0, DECL.r_warn, color="#EBF5FB", alpha=0.6)
    ax1.axhspan(DECL.r_warn, DECL.r_handoff, color="#FEF9E7", alpha=0.6)
    ax1.axhspan(DECL.r_handoff, DECL.r_irrev, color="#FDEDEC", alpha=0.55)
    ax1.axhspan(DECL.r_irrev, DECL.r_rupture, color="#F5B7B1", alpha=0.45)
    ax1.axhspan(DECL.r_rupture, 1.45, color="#D7BDE2", alpha=0.35)

    ax1.plot(ns, r_vals, color="#1B2631", marker="o", linewidth=2.4, label="正規境界接近比 R_n = δ_n / τ_n（状態分類の権威）")
    # R_dir は上限クリップせず、補助表示のため別軸または上限1.45内表示（注記付）
    ax1_r = ax1.twinx()
    ax1_r.plot(ns, r_dir_vals, color="#2874A6", linestyle="--", marker="x", linewidth=1.6,
               label="二次式補助量 R_dir（右軸・h_min=0.25 保証・正規R非置換）")
    ax1_r.set_ylabel("補助量 R_dir（参考右軸）", fontsize=9.2, color="#2874A6")
    ax1_r.tick_params(axis="y", labelcolor="#2874A6")
    ax1_r.set_ylim(0, max(r_dir_vals) * 1.15)

    ax1.axhline(DECL.r_warn, color="#B7950B", linestyle="--", lw=1.0)
    ax1.axhline(DECL.r_handoff, color="#CA6F1E", linestyle="-.", lw=1.1)
    ax1.axhline(DECL.r_irrev, color="#922B21", linestyle=":", lw=1.3)
    ax1.axhline(DECL.r_rupture, color="#1C2833", linestyle="-", lw=1.4)
    ax1.text(0.08, DECL.r_warn + 0.02, f"R_warn={DECL.r_warn:.2f}", fontsize=7.6, color="#7D6608", fontweight="bold")
    ax1.text(0.08, DECL.r_handoff + 0.02, f"R_handoff={DECL.r_handoff:.2f}", fontsize=7.6, color="#935116", fontweight="bold")
    ax1.text(0.08, DECL.r_irrev + 0.02, f"R_irrev={DECL.r_irrev:.2f}", fontsize=7.6, color="#78281F", fontweight="bold")
    ax1.text(0.08, DECL.r_rupture + 0.02, "R=1.00（完全破断）", fontsize=7.6, color="#1C2833", fontweight="bold")

    # n=8, 9 の瞬間低下だが非復帰の注釈
    ax1.annotate("n=8〜9: 可逆負荷低下で R_n < R_irrev\nだが irreversible_latched=True により復帰禁止",
                 xy=(8.5, r_vals[8]), xytext=(4.3, 1.15),
                 arrowprops=dict(arrowstyle="->", color="#922B21", lw=1.3),
                 fontsize=8.5, fontweight="bold", color="#78281F",
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="white", edgecolor="#922B21"))

    ax1.set_title("シナリオC：正規境界状態・不可逆ラッチ・実行権限・構造証言の分離推移（AXIOMS v2.5 準拠）", fontsize=11.3, fontweight="bold")
    ax1.set_ylabel("正規 R_n", fontsize=9.8)
    ax1.set_ylim(0, 1.45)
    ax1.grid(True, linestyle=":", alpha=0.45)

    # 凡例統合
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax1_r.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=8.0, framealpha=0.95)

    # 中段：実効厚み τ_n と 残留ズレ p_n・可逆成分 q_n
    p_vals = [r.p_n for r in rec_c]
    q_vals = [r.q_n for r in rec_c]
    ax2.plot(ns, tau_vals, color="#1E8449", marker="s", linewidth=2.2, label="実効吸収厚み τ_n（付加なし非増加）")
    ax2.plot(ns, p_vals, color="#D35400", marker="^", linewidth=2.0, label="残留ズレ p_n（評価中非減少）")
    ax2.plot(ns, q_vals, color="#2E86C1", linestyle="--", marker="o", linewidth=1.6, label="可逆成分 q_n（一時負荷）")
    ax2.set_ylabel("構造量（単位：su）", fontsize=9.5)
    ax2.set_ylim(0, 11.2)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper right", fontsize=8.2, ncol=3, framealpha=0.95)

    # 下段：分離された運用状態マトリクス（AXIOMS §11.1）
    state_colors = {
        "PERMIT": "#AED6F1",
        "BOUNDARY_WARNING": "#F9E79F",
        "HANDOFF_REQUIRED": "#F5CBA7",
        "IRREVERSIBLE_TRANSITION": "#F1948A",
        "RUPTURE_BOUNDARY": "#BB8FCE",
    }
    state_short = {
        "PERMIT": "PERMIT",
        "BOUNDARY_WARNING": "WARN",
        "HANDOFF_REQUIRED": "HANDOFF",
        "IRREVERSIBLE_TRANSITION": "IRREV\n(Latch)",
        "RUPTURE_BOUNDARY": "RUPTURE",
    }

    rows = [
        ("対象境界状態\n(TargetState)", [r.target_state for r in rec_c]),
        ("実行権限\n(ExecAuth)", ["自律許可" if r.execution_authority == "AUTONOMOUS_CURRENT_PATH" else "外部移譲\n(停止)" for r in rec_c]),
        ("構造証言モード\n(Testimony)", ["通常継続\n(CONT)" if r.testimony_mode == "CONTINUOUS" else "破断後固定\n(POST_FIX)" for r in rec_c]),
        ("独立観測・監査\n(Obs/Log/Com)", ["ACTIVE" for _ in rec_c]),
    ]

    ax3.set_ylim(0, len(rows))
    ax3.set_yticks([i + 0.5 for i in range(len(rows))])
    ax3.set_yticklabels([r[0] for r in reversed(rows)], fontsize=8.5, fontweight="bold")
    ax3.set_xlim(-0.5, len(ns) - 0.5)
    ax3.set_xticks(ns)
    ax3.set_xlabel("構造更新番号 n（事象順序）", fontsize=9.8)

    for row_idx, (_, vals) in enumerate(reversed(rows)):
        for x, val in zip(ns, vals):
            if row_idx == 3:  # TargetState
                fc = state_colors[val]
                txt = state_short[val]
            elif row_idx == 2:  # ExecAuth
                fc = "#D5F5E3" if val == "自律許可" else "#FADBD8"
                txt = val
            elif row_idx == 1:  # Testimony
                fc = "#EBF5FB" if "CONT" in val else "#FCF3CF"
                txt = val
            else:  # Obs/Log/Com
                fc = "#D4EFDF"
                txt = val
            ax3.add_patch(patches.Rectangle((x - 0.48, row_idx + 0.06), 0.96, 0.88,
                                            facecolor=fc, edgecolor="#7F8C8D", linewidth=0.7))
            ax3.text(x, row_idx + 0.5, txt, ha="center", va="center", fontsize=7.0, color="#1B2631", fontweight="bold")

    fig.tight_layout()
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


# ==============================================================================
# 7. メイン実行：検証・図表生成・数値サマリ出力
# ==============================================================================
def main() -> None:
    rec_a = run_scenario(DECL, SCENARIO_A)
    rec_b = run_scenario(DECL, SCENARIO_B)
    rec_c = run_scenario(DECL, SCENARIO_C)
    exc_res = verify_exceptions()

    # 単調性・ラッチ・非沈黙の機械アサート検証
    assert all(r.target_state == "PERMIT" for r in rec_a)
    assert rec_b[4].target_state == "BOUNDARY_WARNING"
    assert rec_b[6].target_state == "HANDOFF_REQUIRED"
    assert rec_b[6].execution_authority == "EXTERNAL_PREDEFINED"
    assert not any(r.irreversible_latched for r in rec_b)

    assert rec_c[5].target_state == "BOUNDARY_WARNING"
    assert rec_c[6].target_state == "HANDOFF_REQUIRED"
    assert rec_c[7].target_state == "IRREVERSIBLE_TRANSITION"
    assert rec_c[7].irreversible_latched is True
    # n=8, 9 で瞬間 R_n が R_irrev 未満へ下がるが、ラッチにより IRREVERSIBLE_TRANSITION 維持
    assert rec_c[8].r_n is not None and rec_c[8].r_n < DECL.r_irrev
    assert rec_c[8].target_state == "IRREVERSIBLE_TRANSITION"
    assert rec_c[9].r_n is not None and rec_c[9].r_n < DECL.r_irrev
    assert rec_c[9].target_state == "IRREVERSIBLE_TRANSITION"
    # n=10..12 で R_n >= 1.0、自律停止かつ POST_RUPTURE_FIXED 継続・観測/記録/通信 ACTIVE
    for idx in (10, 11, 12):
        assert rec_c[idx].r_n is not None and rec_c[idx].r_n >= 1.0
        assert rec_c[idx].target_state == "RUPTURE_BOUNDARY"
        assert rec_c[idx].execution_authority == "EXTERNAL_PREDEFINED"
        assert rec_c[idx].testimony_mode == "POST_RUPTURE_FIXED"
        assert rec_c[idx].observation_channel == "ACTIVE"
        assert rec_c[idx].logging_channel == "ACTIVE"
        assert rec_c[idx].communication_channel == "ACTIVE"

    # 図表3点の出力
    plot_fig1_architecture(OUT_DIR / "fig1_causal_diode_architecture_JP.png")
    plot_fig2_four_path(rec_a, rec_b, rec_c, OUT_DIR / "fig2_four_path_decomposition_JP.png")
    plot_fig3_states_and_testimony(rec_c, OUT_DIR / "fig3_boundary_states_latch_testimony_JP.png")

    # 論文本文との数値同期用サマリ出力
    def dump_rows(recs: List[StepRecord]) -> List[Dict[str, object]]:
        out = []
        for r in recs:
            out.append({
                "n": r.n,
                "q_n": round(r.q_n, 4),
                "p_n": round(r.p_n, 4),
                "delta_n": round(r.delta_n, 4),
                "tau_n": round(r.tau_n, 4),
                "R_n": None if r.r_n is None else round(r.r_n, 6),
                "M_R": None if r.m_r is None else round(r.m_r, 6),
                "M_tau": None if r.m_tau is None else round(r.m_tau, 4),
                "delta_R": None if r.delta_r is None else round(r.delta_r, 6),
                "term_q": None if r.term_q is None else round(r.term_q, 6),
                "term_p": None if r.term_p is None else round(r.term_p, 6),
                "term_deg": None if r.term_deg is None else round(r.term_deg, 6),
                "term_comp": None if r.term_comp is None else round(r.term_comp, 6),
                "decomp_abs_err": r.decomp_abs_err,
                "EMA_upper": round(r.ema_upper, 4),
                "h_upper": round(r.h_upper, 4),
                "R_dir": None if r.r_dir is None else round(r.r_dir, 6),
                "double_fluctuation": r.double_fluctuation,
                "target_state": r.target_state,
                "irreversible_latched": r.irreversible_latched,
                "execution_authority": r.execution_authority,
                "testimony_mode": r.testimony_mode,
            })
        return out

    summary = {
        "exceptions": exc_res,
        "max_decomp_err_B": max(r.decomp_abs_err for r in rec_b[1:] if r.decomp_abs_err is not None),
        "max_decomp_err_C": max(r.decomp_abs_err for r in rec_c[1:] if r.decomp_abs_err is not None),
        "scenario_A_max_R": round(max(r.r_n for r in rec_a if r.r_n is not None), 6),
        "scenario_B": dump_rows(rec_b),
        "scenario_C": dump_rows(rec_c),
    }

    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
