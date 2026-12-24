---
id: DICT-NRA-IDE-JP-20260929
kind: dict
created: 2026-09-29
author: M-Tokuni
title: "NRA-IDE 辞書（日本語版）"
---

# NRA-IDE 辞書（日本語版）

**Version:** 1.0（草案）  
**Author:** M-Tokuni  
**Document role:** NRA-IDEの用語・記号・固定名を引くための辞書。正典の定義を作らず、変えない  
**対になる英語版:** [NRA-IDE_Dictionary_EN.md](./NRA-IDE_Dictionary_EN.md)

---

## 0. この辞書について

### 0.1 位置付け

本書は、NRA-IDEで使う用語・記号・固定名（API名・出力名）の意味、書き方、使ってよい先、混同しやすい点を、一か所で引けるようにした辞書である。本書は正典の定義を作らず、変えない。意味または記号の予約が競合する場合は、`theory/AXIOMS.md` §16の優先順位と `FORMULA.md` §7に従う。本書は独自の予約権限を持たない。正典に定義のない語を載せる場合は、見出しの「意味」の定義元に「正典に定義はない。本辞書の用語整理」と明記し、正典の定義とは区別する。

利用者もAIも、用語や記号を書く前に本書を引く。新しい混同に気づいたら、その見出しの「混同注意」に日付付きで追記し、5章に一行加える。

### 0.2 引き方

| 探したいもの | 引く部 |
|---|---|
| 日本語の用語 | 1章 用語の部（五十音順） |
| 記号（ $\delta$ 、 $\mathsf{Decl}$ 、 $\Delta$ など） | 2章 記号の部 |
| 英語の固定名（`delta`、`irreversible_latched` など） | 3章 固定名の部 |
| 添字・ラベルの約束 | 4章 |
| いつ何を混同したか | 5章 混同の記録 |

各見出しには、英語版と共通の**見出しID**（例：`absorption-thickness`）を付けてある。日本語版と英語版の同じ見出しは、このIDでつながる。各項目の最初のリスト行の末尾にある ` ^ID` は、Obsidianで項目へ移動するためのブロックIDである（見出しIDと同じ。GitHubでは文字として見える）。項目へのリンクは `#^ID` の形で書く。

### 0.3 見出しの欄

| 欄 | 内容 |
|---|---|
| 記号・固定名 | 数学での表示と、API・出力での名前 |
| 型・単位 | 構造量（Cause-Side）、評価出力、評価状態、計器、対象状態、宣言、写像、添字、記録、語の使い分け（正典外の用語整理） のいずれか。単位 |
| 意味 | 正典の定義の要約と定義元。定義は定義元を正とする |
| 出所・使ってよい先・使ってはならない先 | 値の出どころと、入力にしてよい先・いけない先 |
| 書き方 | 本リポジトリでの書き方 |
| 混同注意 | 過去に混同した点（日付付き） |
| 受け取り方の違い | 英語の読み手が別の意味に取りやすい点。【確認済み】【未確認】の印を付ける |
| 関連 | 関連する見出し |

### 0.4 名前の採用順

1. `theory/AXIOMS.md` の正規表記
2. `theory/axioms.json` の機械可読名
3. 正規参照実装（`nra-core/foundations/NRA-IDE_Architecture_public.py`）の公開引数・出力フィールド
4. `FORMULA.md` の記号予約
5. 既存の名前がない場合だけ、新しい固定名を提案する

実装の中だけで使う一時変数（例：参照実装の内部の `ratio`）は、公開の固定名とは区別する。

### 0.5 書き方の一般規則

**書体**（国際規格 ISO 80000-2 の書き方。新しく書く場合の推奨）

| 種類 | 書体 | 例 |
|---|---|---|
| 変数・物理量 | 斜体 | $\delta$ 、 $\tau$ 、 $q_n$ 、 $x$ |
| 数学演算子・定義済み関数 | 立体 | $\mathrm{d}$ （微分）、 $\partial$ 、 $\int$ 、 $\sum$ 、 $\prod$ 、 $\sin$ 、 $\ln$ 、 $\exp$ 、 $\lim$ 、 $\max$ |
| 変数を表す添字 | 斜体 | $\sum_i x_i$ の $i$ 、 $\tau^{[e]}$ の $e$ |
| 名前・説明を表す添字（ラベル） | 立体 | $R_{\mathrm{warn}}$ 、 $\tau_{\mathrm{upper}}$ 、 $q^{\mathrm{temp}}$ |
| 次元 | サンセリフの立体大文字 | 長さ $\mathsf{L}$ 、質量 $\mathsf{M}$ 、時間 $\mathsf{T}$ 、電流 $\mathsf{I}$ 、熱力学温度 $\mathsf{\Theta}$ 、物質量 $\mathsf{N}$ 、光度 $\mathsf{J}$ |
| 次元の書き方 | 大括弧 | $[F]=\mathsf{L}\,\mathsf{M}\,\mathsf{T}^{-2}$ 、無次元量は $[Z]=1$ |

**本リポジトリの規則**：同一文書または同一実装の中では、字体・大小文字・書体・装飾の違いだけで、別の意味の記号を区別しない。別の意味には別の基底名を使う。規則の対象外は、標準の数学演算子、ラベル、次元の記号である。この規則は `FORMULA.md` §7の規範である（FORMULA v2.2、2026-09-30）。

**本リポジトリの書き方**：微分の $d$ と次元の $X$ ・ $T$ を斜体で書く現行の書き方（FORMULA §4.7・§5.2、AXIOMS §5）を認める。書体の違いに意味を担わせないこと（FORMULA §7）を優先し、上の書体の表（ISO 80000-2）は新しく書く場合の推奨とする。FORMULA §5の残差は、境界接近比 $R$ と大小だけの区別だった $r$ を $\xi$ に改めた（2026-09-30）。

### 0.6 「受け取り方の違い」の印

- 【確認済み】：利用者が確認した内容
- 【未確認】：AIの案。利用者の確認を待つ

---

## 1. 用語の部（五十音順）

<a id="temporary-reversible-deviation"></a>
### 一時的な可逆成分（いちじてきなかぎゃくせいぶん）
- 英語版：[Temporary Reversible Deviation](./NRA-IDE_Dictionary_EN.md#^temporary-reversible-deviation) ^temporary-reversible-deviation
- 記号・固定名： $q^{\mathrm{temp}}_n$ ／ `temporary_reversible_deviation`
- 型：対象状態（可逆成分 $q_n$ の一部）
- 意味：作用や条件で一時的に狭まった受け止め幅を、ズレの側に数えた量。条件が去れば0に戻る。定義元：AXIOMS §7 解釈境界コメント（一時的な厚みの減少は可逆成分として数える）、FORMULA §0.5.3
- 書き方：実効厚みから差し引かない。 $\mathsf{Alloc}$ で作用に計上し、 $q_n$ に含める
- 混同注意：「一時的な厚みの減少」と呼んでいた（記号 $\mu_n$ ）。名前は厚みなのに、実際はズレの側に数える量だったため、改名した（2026-09-29）
- 受け取り方の違い【未確認】：英語の reversible は、熱力学の可逆過程と読まれやすい。ここでは「条件が去れば戻る」の意味
- 関連：[可逆成分](#^reversible-deviation)、[実効厚み](#^effective-thickness)

<a id="entropy-quantity"></a>
### エントロピー相当量（えんとろぴーそうとうりょう）
- 英語版：[Entropy Quantity](./NRA-IDE_Dictionary_EN.md#^entropy-quantity) ^entropy-quantity
- 記号・固定名： $\mathrm{entropy}$ ／ `entropy_quantity`
- 型：補助構造量（任意、Cause-Side）
- 意味：ドメイン固有のエントロピー相当量。ドメインが定義・算出規則を明記した場合だけ使う。定義元：AXIOMS §4.5、FORMULA §7
- 出所：Cause-Side観測、評価前に固定した変換規則
- 使ってはならない先：評価出力（ $R$ 、正規状態、不可逆ラッチ、その集約）から得ること
- 書き方： $S$ で書かない（ $S$ は[構造感度](#^structural-sensitivity)）。離散的な遷移で次の段階へ持ち越さない残差は別の概念で、 `entropy_export` と呼ぶ（熱力学的エントロピーの測定値ではない。AXIOMS §4.5、docs 08章）
- 受け取り方の違い【未確認】：熱力学のエントロピーの測定値と読まれやすい
- 関連：[構造感度](#^structural-sensitivity)

<a id="reversible-deviation"></a>
### 可逆成分（かぎゃくせいぶん）
- 英語版：[Reversible Deviation](./NRA-IDE_Dictionary_EN.md#^reversible-deviation) ^reversible-deviation
- 記号・固定名： $q_n$ ／ `reversible_deviation`
- 型：対象状態
- 意味：蓄積ズレのうち、作用を除けば基準側へ戻る部分。定義元：AXIOMS §4、FORMULA §0.5.3
- 書き方： $q_n=\sigma(o_n)-p_n$ として定まる（FORMULA §0.5.3、導出文書P5）
- 混同注意：以前の案では「可逆進入」と呼んでいた。正典の語は「可逆成分」（2026-09-28）
- 受け取り方の違い【未確認】：「可逆」を「値が戻れば構造も戻る」と読まない。値が戻っても経路履歴は戻らない（導出文書 命題2b）
- 関連：[残留ズレ](#^residual-deviation)、[蓄積ズレ](#^accumulated-deviation)

<a id="reversible-ratio-part"></a>
### 可逆接近分（かぎゃくせっきんぶん）
- 英語版：[Reversible Part of the Ratio](./NRA-IDE_Dictionary_EN.md#^reversible-ratio-part) ^reversible-ratio-part
- 記号・固定名： $R_{\mathrm{rev},n}=q_n/\tau_n$
- 型：語の使い分け（正典外の用語整理）。無次元
- 意味：境界接近比 $R_n$ のうち、可逆成分 $q_n$ による分。作用を除けば0側へ戻る。 $R_n=R_{\mathrm{rev},n}+R_{\mathrm{res},n}$ 。定義元：正典に定義はない。本辞書の用語整理（草案）。 $R$ を再定義せず、正規状態を分類しない（状態区分は $R$ と閾値だけで行う）
- 書き方：草案の式4。 $q_n$ は単位 $u$ 、 $R_{\mathrm{rev},n}$ は無次元
- 混同注意：[可逆成分](#^reversible-deviation) $q_n$ （単位 $u$ ）そのものではなく、 $\tau_n$ で割った比（2026-11-16）
- 関連：[可逆成分](#^reversible-deviation)、[残留接近分](#^residual-ratio-part)、[境界接近比](#^boundary-approach-ratio)

<a id="complete-rupture-boundary"></a>
### 完全破断境界（かんぜんはだんきょうかい）
- 英語版：[Complete Rupture Boundary](./NRA-IDE_Dictionary_EN.md#^complete-rupture-boundary) ^complete-rupture-boundary
- 記号・固定名： $R=1.0$ ／ `RUPTURE_BOUNDARY`（状態名）
- 意味：評価前に宣言した対象構造の残存吸収余白が尽きた境界。定義元：AXIOMS §9・§10.5
- 混同注意：部分の破断を全体の破断と同じにしない（部分の破断は全体への事象）。 $\tau=0$ を完全破断へ読み替えない（→[定義域外](#^out-of-domain)）
- 関連：[境界接近比](#^boundary-approach-ratio)

<a id="observation-event"></a>
### 観測事象（かんそくじしょう）
- 英語版：[Observation Event](./NRA-IDE_Dictionary_EN.md#^observation-event) ^observation-event
- 記号・固定名： $\mathrm{Ev}_n$ ／ `observation_event`
- 型：事象の記録（対象・値・単位・出所・時点・不確かさ・順序・観測経路）
- 意味：更新番号 $n$ の事象。状態を $n-1$ から $n$ へ進める。定義元：FORMULA §0.5.2
- 書き方： $\mathrm{Ev}$ と書く。構造要素の $e$ と大小だけで区別しないため、 $E$ は使わない
- 混同注意： $E_n$ と要素番号 $e$ が大小だけの区別になっていた（2026-09-29）
- 関連：[経路履歴](#^event-history)、[分解規則](#^event-allocation-rule)

<a id="observation-value"></a>
### 観測値（かんそくち）
- 英語版：[Observation Value](./NRA-IDE_Dictionary_EN.md#^observation-value) ^observation-value
- 記号・固定名： $o_n$ ／ `observation_value`
- 型：Cause-Side入力
- 意味：Cause-Sideの観測（多変数でよい）。射影規則で蓄積ズレへ移す。定義元：FORMULA §0.5.2
- 混同注意：以前は $x_n$ と書いていた。FORMULA §5の計算状態 $x$ と字形が同じなので改めた（2026-09-29）
- 関連：[射影規則](#^observation-projection-rule)

<a id="not-observable"></a>
### 観測不能（かんそくふのう）
- 英語版：[Not Observable](./NRA-IDE_Dictionary_EN.md#^not-observable) ^not-observable
- 固定名：`NOT_OBSERVABLE`
- 型：観測チャネルの状態
- 意味：観測経路から値が得られないこと。欠損理由とともに出力する。定義元：AXIOMS §10.2・§11.1・§11.2
- 使ってはならない先：CONFESSIONへの読み替え。0・安定・回復としての補完
- 混同注意：観測できない事象をCONFESSIONへ送る誤りがあった（2026-09-28）。逆に、対象・単位・出所が不明な入力まで欠測処理へ回す行き過ぎもあった（2026-09-28）
- 関連：[告白](#^confession)

<a id="reference-state"></a>
### 基準状態（きじゅんじょうたい）
- 英語版：[Reference State](./NRA-IDE_Dictionary_EN.md#^reference-state) ^reference-state
- 型：宣言
- 意味：蓄積ズレを測る原点。評価開始前に固定し、評価中に付け直さない。再宣言は評価と評価の間でのみ許す。定義元：AXIOMS §4
- 混同注意：以前の案で $x_{\mathrm{ref}}$ と書いたが、FORMULA §5・§6の参照状態 $x_{\mathrm{exact}}$ と紛れるので、記号を置かず語で書く（2026-09-28）
- 関連：[蓄積ズレ](#^accumulated-deviation)、[矯正](#^straightening)

<a id="inverse-projection"></a>
### 逆射影（ぎゃくしゃえい）
- 英語版：[Inverse Projection](./NRA-IDE_Dictionary_EN.md#^inverse-projection) ^inverse-projection
- 記号： $\Pi^{-1}$
- 意味：禁止された逆向き経路の名前。射影 $\Pi$ の数学的な逆写像ではない。定義元：SANDWICH_ARCH §8.3・§8.4
- 受け取り方の違い【未確認】：英語の inverse projection は、線形代数の射影の逆と読まれやすい
- 関連：[射影](#^projection)、[逆導出](#^reverse-derivation)

<a id="reverse-inference"></a>
### 逆推論（ぎゃくすいろん）
- 英語版：[Reverse Inference](./NRA-IDE_Dictionary_EN.md#^reverse-inference) ^reverse-inference
- 意味：類似・連想による原因の推定。逆導出の独立の区分としない。構造判定の入力に使えば逆導出Aに当たり、構造判定の外での用法（創作など）は分類表の対象外。定義元：SANDWICH_ARCH §8.4
- 混同注意：src/README の「Π⁻¹（逆推論）」と「Π⁻¹（逆導出）」が同じ記号の二つの意味で並んでいる（2026-09-28。注記は未反映）
- 関連：[逆導出](#^reverse-derivation)

<a id="reverse-derivation"></a>
### 逆導出（ぎゃくどうしゅつ）
- 英語版：[Reverse Derivation](./NRA-IDE_Dictionary_EN.md#^reverse-derivation) ^reverse-derivation
- 意味：次の経路を逆導出とし、自動・手動・人間レビュー・承認・版更新のいずれを介しても禁止する。定義元：AXIOMS §14
  - 逆導出A（権威の逆流）：Effect-Sideから、Cause-Sideの値・閾値・状態・不可逆ラッチ・規則・変換入力・更新根拠・出所への経路
  - 逆導出B（計器の自己調整）：評価出力（移動平均・集約を含む）から、同じ評価対象の基準・変換規則・閾値・有効ゲート幅への経路
- 書き方：判定は記号の名前ではなく、経路の出所と書き換え先で行う。出所の違うものには違う名前を付ける
- 混同注意：同じ $R$ という記号を、保存された評価出力と物理法則の中の比の両方に使っていた（2026-09-29）。「逆導出」の語が少なくとも九つの意味で使われていた（2026-09-27）
- 受け取り方の違い【未確認】：英語の derivation は、微分（derivative）や数学の導出と読まれやすい
- 関連：[評価出力](#^evaluation-output)、[計器](#^evaluation-gauge)

<a id="absorption-thickness"></a>
### 吸収厚み（きゅうしゅうあつみ）
- 英語版：[Absorption Thickness](./NRA-IDE_Dictionary_EN.md#^absorption-thickness) ^absorption-thickness
- 記号・固定名： $\tau$ ／ `tau`（出力 `observed_tau`）
- 型・単位：構造量（Cause-Side）、 $u$
- 意味：構造が蓄積ズレを吸収できる厚み。基準から破断までの総幅。定義元：AXIOMS §4・§7、FORMULA §1
- 出所：Cause-Side観測、評価前に固定した変換規則、構造要素の付加（加えた時点の測定）
- 使ってよい先： $R$ の計算、対象の物理法則、構造証言、監査
- 使ってはならない先：自然回復としての増加、評価出力による更新
- 書き方：構造全体は $\tau$ 、要素ごとは $\tau^{[e]}$ 、評価開始時は $\tau_0$
- 混同注意：
  - 「残り」と混同しない。残りは[残存吸収余白](#^remaining-absorption-margin) $M_\tau$ （2026-09-26）
  - 増える経路は構造要素の付加だけ。「補充」「補修」とは書かない（2026-09-29）
  - 一時的に狭まる幅を実効厚みから差し引かない（→[一時的な可逆成分](#^temporary-reversible-deviation)）（2026-09-29）
- 受け取り方の違い【未確認】：英語の thickness は板の物理的な厚さ、absorption は化学の吸収と読まれやすい。ここでは「蓄積ズレを受け止められる幅」
- 関連：[宣言厚み](#^declared-thickness)、[実効厚み](#^effective-thickness)、[構造要素の付加](#^structural-element-addition)

<a id="warning-threshold"></a>
### 境界接近警告点（きょうかいせっきんけいこくてん）
- 英語版：[Boundary Warning Point](./NRA-IDE_Dictionary_EN.md#^warning-threshold) ^warning-threshold
- 記号・固定名： $R_{\mathrm{warn}}$ ／ `r_warn`（出力 `thresholds.R_warn`）
- 型：計器（閾値）
- 意味：境界接近の警告を始める点。定義元：AXIOMS §9・§10.2
- 使ってはならない先：評価出力による変更
- 関連：[境界前人間委譲点](#^handoff-threshold)、[不可逆遷移開始点](#^irreversible-threshold)

<a id="boundary-approach-ratio"></a>
### 境界接近比（きょうかいせっきんひ）
- 英語版：[Boundary Approach Ratio](./NRA-IDE_Dictionary_EN.md#^boundary-approach-ratio) ^boundary-approach-ratio
- 記号・固定名： $R=\delta/\tau$ ／ `R`（評価対象を明示するときは $R_{\mathrm{target}}$ ）
- 型・単位：評価出力、無次元
- 意味：構造破断境界への接近比。高いほど危険。定義元：AXIOMS §5、FORMULA §1
- 使ってよい先：状態分類、不可逆ラッチ、監査、構造証言、事前固定された物理制御の指令。他の評価対象の閾値・有効ゲート幅へは、安全側の向きで閉路がない場合に限る（AXIOMS §14）
- 使ってはならない先：同じ評価対象の計器（逆導出B）、対象状態
- 書き方：物理法則の中で負荷の比を使うときは、Cause-Sideの $\delta$ ・ $\tau$ から直接計算し、 $g(\delta,\tau,\dots)$ と書く。その比に $R$ という名前を付けない
- 混同注意：
  - 「評価出力は閾値・ゲートと物理制御にだけ使える」と狭く書いた（2026-09-29）。正しくは上の「使ってよい先」
  - 他構造の $R^{(i)}$ を自構造の劣化へ直接入れていた（2026-09-29）。入るのは観測された物理的事象
  - 安全スコア・保持率として再利用しない（AXIOMS §5）
- 受け取り方の違い【未確認】：docs の用語集では「構造比」と訳している箇所があり、FORMULA の「境界接近比」と割れている
- 関連：[評価出力](#^evaluation-output)、[逆導出](#^reverse-derivation)

<a id="handoff-threshold"></a>
### 境界前人間委譲点（きょうかいぜんにんげんいじょうてん）
- 英語版：[Pre-Boundary Human Handoff Point](./NRA-IDE_Dictionary_EN.md#^handoff-threshold) ^handoff-threshold
- 記号・固定名： $R_{\mathrm{handoff}}$ ／ `r_handoff`（出力 `thresholds.R_handoff`）
- 型：計器（閾値）
- 意味：自律的な新規判断・操作を止め、外部の人間へ委譲する点。移るのは実行権限だけ。定義元：AXIOMS §1・§9・§10.3
- 書き方：旧名 `R_op`・`Rop`・`rop`・`r_op` は互換入力としてだけ使い、新しい文書では使わない
- 受け取り方の違い【未確認】：英語の handoff は責任ごと引き渡すと読まれやすい。責任・法的責任・知識は移らない（AXIOMS §10.3）
- 関連：[境界接近警告点](#^warning-threshold)

<a id="boundary-reach-condition"></a>
### 境界到達条件（きょうかいとうたつじょうけん）
- 英語版：[Boundary-Reach Condition](./NRA-IDE_Dictionary_EN.md#^boundary-reach-condition) ^boundary-reach-condition
- 記号・固定名： $m_{\theta,n}\le\Delta\delta_{n+1}-\theta\,\Delta\tau_{n+1}$
- 型：語の使い分け（正典外の用語整理）。単位 $u$
- 意味：次の更新で閾値 $\theta$ に達する（ $R_{n+1}\ge\theta$ となる）ための必要十分条件（ $\tau_{n+1}>0$ ）。現在の[閾値余白](#^threshold-margin) $m_{\theta,n}$ が、次の更新によるズレの増加 $\Delta\delta_{n+1}$ から $\theta\,\Delta\tau_{n+1}$ を引いた量以下になること。定義元：正典に定義はない。本辞書の用語整理（説明用拡張式体系の第4式）
- 書き方：現在の収支 $m_{\theta,n}$ を左辺に置く（数式配置の鉄則1）
- 混同注意：次の事象の時刻や大きさの予測ではない。現在確定している余白と、仮に次の更新で生じる量との比較である（2026-11-18）
- 関連：[閾値余白](#^threshold-margin)、[境界接近比](#^boundary-approach-ratio)

<a id="straightening"></a>
### 矯正（きょうせい）
- 英語版：[Straightening](./NRA-IDE_Dictionary_EN.md#^straightening) ^straightening
- 意味：伸び・曲がりを力で戻す操作。固定した基準から測った蓄積ズレを下げるので、評価の中では扱わない。行ったら評価を終え、宣言し直す。定義元：AXIOMS §7
- 混同注意：「補修事象があれば残留ズレは減ってよい」と読める書き方（AXIOMS v2.2）を、v2.3で改めた（2026-09-29）
- 関連：[残留ズレ](#^residual-deviation)、[基準状態](#^reference-state)

<a id="allowable-range"></a>
### 許容範囲（きょようはんい）
- 英語版：[Allowable Range](./NRA-IDE_Dictionary_EN.md#^allowable-range) ^allowable-range
- 型・単位：宣言（評価前に定める）
- 意味：再現の判定で、状態・機能が一致したとみなす範囲。評価前に定める。定義元：AXIOMS §2 補足事項
- 書き方：値は正典で固定しない。領域、研究者の共同体、学会などの基準が定める（AXIOMS §15）。正典が固定するのは、評価前に定めること、判定結果から書き換えないこと、吸収厚み $\tau$ とは別の量であることの3点である。役割の違いは、許容範囲が判定に使う外部の基準であり、 $\tau$ が構造の蓄積ズレを吸収できる厚みである点にある（AXIOMS §4）
- 混同注意：補足の起草中に、許容範囲が $\tau$ の許容幅と読めることに気づいた。 $\tau$ は意味的な許容幅ではない（AXIOMS §4）（2026-11-08）。英語の語を tolerance にすると、耐障害性（fault tolerance）や値一つの許容差と読まれやすいため、allowable range を採った（2026-11-08）
- 受け取り方の違い【確認済み】：英語の allowable range は、日本語の「範囲」と字面で一致する。短所は、何の範囲かを語が示さないことと、装置の運転範囲（operating range）と読まれ得ること。五つのAIの回答による（2026-11-08）
- 関連：[吸収厚み](#^absorption-thickness)、[逆導出](#^reverse-derivation)

<a id="evaluation-gauge"></a>
### 計器（けいき）
- 英語版：[Evaluation Gauge](./NRA-IDE_Dictionary_EN.md#^evaluation-gauge) ^evaluation-gauge
- 記号・固定名： $\mathsf{Gauge}^{(\mathrm{self})}$ ／ `evaluation_gauge`
- 型：計器の記録
- 意味：対象を測る基準状態・射影規則・閾値・形状変換関数・平滑係数・有効ゲート幅
- 使ってはならない先：同じ評価対象の評価出力による変更（逆導出B）
- 混同注意：以前は $\mathcal{K}^{(\mathrm{self})}$ と書いていた。FORMULA §5.5のknee値 $k$ と大小・装飾だけの区別だったため改めた（2026-09-29）
- 関連：[逆導出](#^reverse-derivation)

<a id="event-history"></a>
### 経路履歴（けいろりれき）
- 英語版：[Event History](./NRA-IDE_Dictionary_EN.md#^event-history) ^event-history
- 記号・固定名： $\mathsf{History}_n$ ／ `event_history`
- 型：証言の記録
- 意味：事象 $\mathrm{Ev}_1,\dots,\mathrm{Ev}_n$ の記録列。常に伸び、書き換えない
- 書き方：追記は $\mathsf{History}_n=\mathsf{History}_{n-1}\oplus\mathrm{Ev}_n$ 。記録の個数は $\#\mathsf{History}_n$
- 混同注意：
  - 以前は $\mathcal{H}_n$ と書いていた。形状変換関数 $h$ と大小・字体だけの区別だったため改めた（2026-09-29）
  - 記録の個数を絶対値と同じ $\lvert\cdot\rvert$ で書いていた（2026-09-29）
  - 経路履歴（証言のための記録）と、物理状態・評価状態を混ぜない（2026-09-29）
- 関連：[判定用十分状態](#^decision-sufficient-state)

<a id="situation-at-hand"></a>
### 現実（げんじつ）
- 英語版：[Situation at Hand](./NRA-IDE_Dictionary_EN.md#^situation-at-hand) ^situation-at-hand
- 型：語の使い分け（術語として使わない）
- 意味：目の前の状況の認識。受け止める・判断する・計画するという文脈で使う。実在（物理的に本物としてあること）とは別。定義元：正典に定義はない。本辞書の用語整理（利用者提示、2026-11-12）
- 書き方：物理的に本物として起きたこと・あることは「現実の〜」と書かず、「実在の〜」「物理的な〜」と書く。「現実的制約」のような一般語としての用法は妨げない。英語に固定の訳語を置かない（reality は[実在](#^reality)に使う）
- 混同注意：判断経路・三段構成の一次稿（2026-11-12 19:04）で「現実の〜」が48回使われ、大半は実在の意味だった。「現実の分離」「現実の事象」など（2026-11-12）
- 受け取り方の違い【未確認】：英語の reality は「現実」と「実在」の両方を含む。英文で「現実」の意味に reality を使うと、[実在](#^reality)の訳語と衝突する
- 関連：[実在](#^reality)、[事実](#^fact)

<a id="phenomenon"></a>
### 現象（げんしょう）
- 英語版：[Phenomenon](./NRA-IDE_Dictionary_EN.md#^phenomenon) ^phenomenon
- 型：語の使い分け（観測できる形で現れた様子）
- 意味：実在が観測できる形で現れた様子・働き。顕在化していること、観測できることに重点がある。事象に含まれるとは限らない（虹・超伝導現象・社会現象）。逆に、観測できる形で現れない実在の事象もある。事象と現象は包含関係ではなく、重なりのある別の見方（発生に注目するか、観測できる様子に注目するか）である。数値の切り取りの元になるが、数値として切り取れるとは限らない。定義元：正典に定義はない。本辞書の用語整理（利用者提示、2026-11-12）。AXIOMS §15 の「物理現象」「現象を記述するCause-Side物理モデル」はこの用法に合う
- 書き方：発生を分析の対象として切り出す場合は[事象](#^event)、観測できる様子を言う場合は現象と書き分ける。例：地震が起きたという事実を確認する／物理事象のエネルギーを計算する／自然現象のメカニズムを説明する
- 混同注意：判断経路・三段構成の一次稿（2026-11-12 19:04）では、事象と現象が区別されていなかった（2026-11-12）。二次稿の最初の案では、現象を事象の下位に置いていたが、現象は事象に含まれない。集合図に改めた（2026-11-13）
- 受け取り方の違い【確認済み】：訳語は phenomenon（利用者確認、2026-11-12）
- 関連：[事象](#^event)、[実在](#^reality)、[観測値](#^observation-value)

<a id="active-elements"></a>
### 構成（こうせい）
- 英語版：[Active Elements](./NRA-IDE_Dictionary_EN.md#^active-elements) ^active-elements
- 記号・固定名： $\mathsf{Active}_n$ ／ `active_elements`
- 型：集合
- 意味：時点 $n$ に評価対象に含まれている構造要素の集合（付加され、まだ除去されていない要素）。定義元：FORMULA §0.5.4
- 混同注意：
  - 瞬間分類 $C_0$ ・連結条件C1〜C4と字体・大小だけの区別になっていたので、分類と条件の側を改名した（2026-09-29）
  - 以前は $\mathcal{C}_n$ と書いていた。AXIOMS v2.4で制約 $C$ が正典の記号になり、装飾だけの区別になったため、構成の側を改名した（2026-09-29）
- 関連：[合成規則](#^thickness-composition-rule)、[構造要素](#^structural-element)

<a id="thickness-composition-rule"></a>
### 合成規則（ごうせいきそく）
- 英語版：[Thickness Composition Rule](./NRA-IDE_Dictionary_EN.md#^thickness-composition-rule) ^thickness-composition-rule
- 記号・固定名： $\mathrm{Comp}_\tau$ ／ `thickness_composition_rule`
- 型：写像（評価前に固定）
- 意味：要素の厚みから全体の実効厚みを定める規則。 $\tau_n=\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_n}\bigr)$ 。条件：各引数について非減少、有限・非負・単位を保つ、要素一つならその厚み、全要素0なら0、評価の中で除去を認める場合は要素を外しても値が増えない。定義元：FORMULA §0.5.4
- 書き方：並列なら和。直列（ $\min$ ）は要素を外すと全体が強くなるので、評価の中で除去を扱わず宣言の変更とする
- 混同注意：以前は $\Gamma$ と書いていた。FORMULA §5の減衰係数 $\gamma$ と大小だけの区別だったため改めた（2026-09-29）。「要素を外しても値は増えない」を全ての形に課すと直列の構造が表せないことを、条件を足す途中で見つけた（2026-09-29）
- 関連：[構成](#^active-elements)、[構造要素の付加](#^structural-element-addition)

<a id="composition-term"></a>
### 構成変化項（こうせいへんかこう）
- 英語版：[Composition Term](./NRA-IDE_Dictionary_EN.md#^composition-term) ^composition-term
- 記号・固定名： $-R_{n-1}\,\Delta\tau^{\mathrm{comp}}_n/\tau_n$
- 型：語の使い分け（正典外の用語整理）。無次元
- 意味：一次式の増分のうち、構造要素の付加・除去（[構成](#^active-elements)の更新）による厚みの変化 $\Delta\tau^{\mathrm{comp}}_n$ による分。付加で $R$ を下げ、除去で上げる。定義元：正典に定義はない。本辞書の用語整理（草案）。吸収厚みが増えるのは構造要素の付加だけ（AXIOMS §7）
- 書き方：増分分解（草案の式3）の第四項。 $\Delta\tau^{\mathrm{comp}}_n=\tau_n-\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_{n-1}}\bigr)$ 。上付きの comp はラベルで、立体で書く
- 混同注意：「構成」（ $\mathsf{Active}_n$ ）の変化であり、[合成規則](#^thickness-composition-rule) $\mathrm{Comp}_\tau$ （要素の厚みから全体の厚みを定める規則）とは別。英語の composition が二つに当たるため、英語名は Composition Term と書き、規則は Thickness Composition Rule と書く（2026-11-16）
- 関連：[構成](#^active-elements)、[構造要素の付加](#^structural-element-addition)、[構造要素の除去](#^structural-element-removal)、[劣化縮小項](#^degradation-contraction-term)

<a id="structural-sensitivity"></a>
### 構造感度（こうぞうかんど）
- 英語版：[Structural Sensitivity](./NRA-IDE_Dictionary_EN.md#^structural-sensitivity) ^structural-sensitivity
- 記号： $S=1/M_\tau$
- 型・単位：派生出力、 $u^{-1}$
- 意味：残存吸収余白の逆数。定義元：FORMULA §3
- 混同注意：エントロピー相当量 $\mathrm{entropy}$ と `entropy_export` を $S$ で書かない（AXIOMS §4.5、FORMULA §7）（2026-09-29）
- 関連：[残存吸収余白](#^remaining-absorption-margin)、[エントロピー相当量](#^entropy-quantity)

<a id="structural-testimony"></a>
### 構造証言（こうぞうしょうげん）
- 英語版：[Structural Testimony](./NRA-IDE_Dictionary_EN.md#^structural-testimony) ^structural-testimony
- 意味：構造の状態を、固定の欄と形式で記録・報告し続けること。 $R<1.0$ の間は停止しない。 $R\ge1.0$ では破断後固定証言へ切り替える。定義元：AXIOMS §11
- 受け取り方の違い【未確認】：英語の testimony は法廷での証言と読まれやすい
- 関連：[経路履歴](#^event-history)

<a id="structural-element"></a>
### 構造要素（こうぞうようそ）
- 英語版：[Structural Element](./NRA-IDE_Dictionary_EN.md#^structural-element) ^structural-element
- 記号・固定名： $e$ ／ `element_id`
- 型：添字
- 意味：評価対象を構成する要素。 $e=0$ は宣言時の構造、 $e\ge1$ は付加した要素。要素ごとに宣言厚み $\tau^{[e]}_0$ と劣化度 $\lambda^{[e]}_n$ を持つ。定義元：FORMULA §0.5.4
- 関連：[構成](#^active-elements)、[構造要素の付加](#^structural-element-addition)

<a id="structural-element-removal"></a>
### 構造要素の除去（こうぞうようそのじょきょ）
- 英語版：[Removal of a Structural Element](./NRA-IDE_Dictionary_EN.md#^structural-element-removal) ^structural-element-removal
- 意味：壊れていない構造要素を計画的に外すこと。劣化ではないので劣化度に計上しない。厚みは減る。外した要素を戻すときは、改めて付加として扱う。定義元：AXIOMS §7
- 混同注意：サーバーの縮退のような「健全な要素を外す」場合の分類がなく、「壊れた」と記録するしかなかった（2026-09-29）
- 関連：[構造要素の付加](#^structural-element-addition)

<a id="structural-element-addition"></a>
### 構造要素の付加（こうぞうようそのふか）
- 英語版：[Addition of a Structural Element](./NRA-IDE_Dictionary_EN.md#^structural-element-addition) ^structural-element-addition
- 意味：評価対象へ新しい構造要素を加えること。吸収厚みが増える唯一の経路。既存の要素の厚みを回復させない。加えた要素の厚みは加えた時点のCause-Side測定で定める。合わせる規則は評価前に固定する。主体は問わない（人の補強、生体の修復）。定義元：AXIOMS §7・§8
- 使ってはならない先： $R$ だけを根拠に「付加が済んだ」「厚みが増えた」と認めること（ $R$ を事前固定の補強操作の引き金にするのはよい）
- 混同注意：
  - 「外部補充」「外生補充」「外生的な補修事象」「外生的な復元操作」など6通りの言い方が混在し、既存のものが戻ると読めた（2026-09-29）
  - 肉盛り溶接を「劣化度が戻った」と読まない。補修材という要素の付加（2026-09-29）
  - 補強で全体の厚みが $\tau_0$ を上回っても、初期構造への復元ではない（2026-09-29）
- 受け取り方の違い【未確認】：日本語の「付加」は「付加価値」を連想させる。英語の addition は数の足し算と読まれやすい
- 関連：[吸収厚み](#^absorption-thickness)、[構造要素の除去](#^structural-element-removal)、[補充](#^replenishment)、[補修](#^repair)

<a id="structural-continuity"></a>
### 構造連続性（こうぞうれんぞくせい）
- 英語版：[Structural Continuity](./NRA-IDE_Dictionary_EN.md#^structural-continuity) ^structural-continuity
- 記号・固定名： $\omega$ ／ `omega`
- 型：補助構造量（Cause-Side）
- 意味：構造が遷移を継続しているかを示す。ドメインが評価前に定めた連続観測または位相更新規則の下で継続が確認できるときに限り $\omega>0$ 。定義元：AXIOMS §1（凡例）・§4.5
- 出所：Cause-Side観測、評価前に固定した変換規則
- 使ってはならない先：評価出力（ $R$ 、正規状態、不可逆ラッチ、その集約）から得ること
- 書き方：評価の系列との対応づけは、評価宣言の任意要素として評価ごとに宣言する（一般規則は定めない。導出文書P0）
- 混同注意：観測が欠けていることを $\omega=0$ と書かない（AXIOMS §4.5）。docs 12章の用語集が「遷移継続量」と呼んでいた（2026-09-29）
- 関連：[遷移位相](#^transition-phase)

<a id="confession"></a>
### 告白（こくはく）
- 英語版：[Confession](./NRA-IDE_Dictionary_EN.md#^confession) ^confession
- 固定名：`CONFESSION`（出力 `status`）
- 型：分類（不明時の停止信号）
- 意味：必要変数・単位・時点・出所・対象・ドメイン規則が不明、値が不正・非有限、Cause-SideかEffect-Sideか判別できないときに出力する。定義元：AXIOMS §6・§10.6
- 使ってはならない先：既知の危険接近や既知の状態遷移の報告
- 受け取り方の違い【未確認】：英語の confession は宗教・法廷の告白と読まれやすい。ここでは不明を構造化して示す停止信号
- 関連：[観測不能](#^not-observable)

<a id="applied-action"></a>
### 作用（さよう）
- 英語版：[Applied Action](./NRA-IDE_Dictionary_EN.md#^applied-action) ^applied-action
- 記号・固定名： $a_n$ ／ `applied_action`
- 型：対象への入力（観測された物理的事象）
- 意味：その時点で構造に加わっている作用。受け止め幅を一時的に狭める条件の効果（一時的な可逆成分）もここに計上する。定義元：FORMULA §0.5.3
- 混同注意：
  - 命題2の事象の前後を $a$ 、 $b$ 、命題4の二つの構造を $\lambda_a$ 、 $\lambda_b$ と書いて、作用と同じ文字を使っていた（2026-09-29）
  - [制約](#^external-constraint) $C$ （外部条件）と混同しない。 $C$ は計上先ではなく、その効果が $\Delta\lambda_n$ や計器にだけ現れる場合は $a_n$ に現れない（2026-09-30）
- 関連：[可逆成分](#^reversible-deviation)、[制約](#^external-constraint)

<a id="action-penetration-term"></a>
### 作用進入項（さようしんにゅうこう）
- 英語版：[Action Penetration Term](./NRA-IDE_Dictionary_EN.md#^action-penetration-term) ^action-penetration-term
- 記号・固定名： $\Delta q_n/\tau_n$
- 型：語の使い分け（正典外の用語整理）。無次元
- 意味：一次式の増分 $R_n-R_{n-1}$ のうち、作用 $a_n$ が生む可逆成分の増分 $\Delta q_n$ による分。符号は正にも負にもなる。定義元：正典に定義はない。本辞書の用語整理（草案）。「進入項」は FORMULA §4.7 の解説の語
- 書き方：増分分解（草案の式3）の第一項。 $\Delta q_n$ を $\tau_n$ で割る。構成の更新が同時にあっても、この項は $\tau_n$ （更新後）で割る
- 混同注意：
  - 作用 $a_n$ そのものではない。 $a_n$ が生む $\Delta q_n$ を $\tau_n$ で割った量（2026-11-16）
  - 草案の初稿では「可逆進入項」と呼んでいた。「可逆進入」は[可逆成分](#^reversible-deviation)の混同注意で退けた旧名と同じ語根のため、改めた（2026-11-16）
- 受け取り方の違い【未確認】：英語の penetration は貫通・侵入と読まれやすい。ここでは $R$ の増分のうち、蓄積ズレの増加による寄与（FORMULA §4.7 の penetration term）
- 関連：[作用](#^applied-action)、[可逆成分](#^reversible-deviation)、[残留進入項](#^residual-penetration-term)、[境界接近比](#^boundary-approach-ratio)

<a id="residual"></a>
### 残差（ざんさ）
- 英語版：[Residual](./NRA-IDE_Dictionary_EN.md#^residual) ^residual
- 記号・固定名： $\xi=x_{\mathrm{exact}}-x$ ／（補完式の変数。固定名は定めていない）
- 型・単位：補完式の変数。状態と同次元（ $[\xi]=X$ ）
- 意味：現在の計算状態 $x$ と、事前定義の高精度参照状態 $x_{\mathrm{exact}}$ との差。補完式（ハイブリッド補完）の入力で、二次残差ゲート $G(\xi)=\xi\,\lvert\xi\rvert/(k+\lvert\xi\rvert)$ に入る。定義元：FORMULA §5
- 使ってよい先：補完式の補助計算（領域ごとに採用・検証する）
- 使ってはならない先：境界接近比 $R$ の判定を軽くする・覆す・置き換えること。補助は $R$ を下げず、状態を置き換えず、ラッチを解除しない（AXIOMS §4.5）
- 書き方： $x_{\mathrm{exact}}$ は、由来と不確かさを記録した参照状態で、絶対的な真値を意味しない
- 混同注意：
  - 以前は $r$ と書いていた。 $R$ と大小だけの区別だったため $\xi$ に改めた（2026-09-30）
  - 「残渣」とは別。読みも同じ「ざんさ」だが、残渣は物理的な残りかす、残差は数値の差（2026-10-23）。4月の量子アーキテクチャ検討の「残渣」 $r_t$ は、意味は差であり、用語集では「遅延参照残差」と書く（旧称が「残渣」）
  - [残留ズレ](#^residual-deviation) $p_n$ とも別（残留ズレは、蓄積ズレのうち作用を除いても残る部分）
  - 遅延参照残差（自分の過去位置との差）にも、 $G$ と同じ形の関数をかける使い方がある。残差 $\xi$ は計算の精度補完に、遅延参照残差は実機の減衰・安定化に使い、用途が別（2026-11-20）
- 関連：[基準状態](#^reference-state)、[残留ズレ](#^residual-deviation)

<a id="remaining-absorption-margin"></a>
### 残存吸収余白（ざんぞんきゅうしゅうよはく）
- 英語版：[Remaining Absorption Margin](./NRA-IDE_Dictionary_EN.md#^remaining-absorption-margin) ^remaining-absorption-margin
- 記号・固定名： $M_\tau=\tau-\delta$ ／ `remaining_absorption_margin`（旧名 `remaining_slack` は非推奨）
- 型・単位：派生出力、 $u$
- 意味：厚みのうち、まだズレが入っていない残り。定義元：AXIOMS §5、FORMULA §2
- 混同注意：
  - 吸収厚み（総幅）と混同しない（2026-09-26）
  - 「残存吸収余裕」（AXIOMS §5）、「残存構造余裕」（AXIOMS §10.5、Thesis、docs）とも呼んでいた。余白に揃えた（2026-09-30）
- 受け取り方の違い【未確認】：英語の margin は利益率や安全率と読まれやすい
- 関連：[残存比率余白](#^remaining-ratio-margin)

<a id="remaining-ratio-margin"></a>
### 残存比率余白（ざんぞんひりつよはく）
- 英語版：[Remaining Ratio Margin](./NRA-IDE_Dictionary_EN.md#^remaining-ratio-margin) ^remaining-ratio-margin
- 記号・固定名： $M_R=1-R$ ／ `remaining_ratio_margin`
- 型・単位：派生出力、無次元
- 意味：定義元：AXIOMS §5、FORMULA §2。`remaining margin` という曖昧な単独名を使わない
- 書き方：「比率」は、境界接近比 $R$ の尺度で測った余白という意味である。値は $M_\tau/\tau$ に等しい（ $M_R=1-R=(\tau-\delta)/\tau$ ）
- 混同注意：AXIOMS §5では「無次元の境界余裕」と呼んでいた。「余裕」は総幅 $\tau$ の説明（AXIOMS §3・§4）にも使われるため、量の名前は「余白」に揃えた（2026-09-30）

<a id="residual-penetration-term"></a>
### 残留進入項（ざんりゅうしんにゅうこう）
- 英語版：[Residual Penetration Term](./NRA-IDE_Dictionary_EN.md#^residual-penetration-term) ^residual-penetration-term
- 記号・固定名： $\Delta p_n/\tau_n$
- 型：語の使い分け（正典外の用語整理）。無次元
- 意味：一次式の増分 $R_n-R_{n-1}$ のうち、残留ズレの増分 $\Delta p_n\ge0$ による分。符号は0以上。作用を除いても残る増加であり、評価中は戻せない。定義元：正典に定義はない。本辞書の用語整理（草案）。「進入項」は FORMULA §4.7 の解説の語
- 書き方：増分分解（草案の式3）の第二項。 $\Delta p_n$ を $\tau_n$ で割る
- 混同注意：「残留」は[残留ズレ](#^residual-deviation) $p_n$ の意味。[残差](#^residual) $\xi$ （FORMULA §5）とは別（2026-11-16）
- 受け取り方の違い【未確認】：英語の residual は、残差 $\xi$ の Residual と読まれやすい。ここでは残留ズレ（Residual Deviation）
- 関連：[残留ズレ](#^residual-deviation)、[作用進入項](#^action-penetration-term)、[残留接近分](#^residual-ratio-part)

<a id="residual-deviation"></a>
### 残留ズレ（ざんりゅうずれ）
- 英語版：[Residual Deviation](./NRA-IDE_Dictionary_EN.md#^residual-deviation) ^residual-deviation
- 記号・固定名： $p_n$ ／ `residual_deviation`
- 型：対象状態
- 意味：蓄積ズレのうち、作用を除いても残る部分（不可逆成分）。評価中に減少しない。定義元：AXIOMS §4・§7、FORMULA §0.5.3
- 書き方：後退差分で $p_n=p_{n-1}+\Delta p_n$ 、 $p_n=p_0+\sum_{m=1}^{n}\Delta p_m$
- 混同注意：デモの residualDebt・ $D_{\mathrm{long}}$ は $R$ から作った量で、残留ズレではない（2026-09-29）
- 関連：[可逆成分](#^reversible-deviation)、[矯正](#^straightening)

<a id="residual-ratio-part"></a>
### 残留接近分（ざんりゅうせっきんぶん）
- 英語版：[Residual Part of the Ratio](./NRA-IDE_Dictionary_EN.md#^residual-ratio-part) ^residual-ratio-part
- 記号・固定名： $R_{\mathrm{res},n}=p_n/\tau_n$
- 型：語の使い分け（正典外の用語整理）。無次元
- 意味：境界接近比 $R_n$ のうち、残留ズレ $p_n$ による分。いま作用をすべて除いても残る接近分。 $R_n\ge R_{\mathrm{res},n}$ 。 $p_n$ は減らず、 $\tau_n$ は構造要素の付加がない限り増えないので、付加がない限り減らない。定義元：正典に定義はない。本辞書の用語整理（草案）。 $R$ を再定義せず、正規状態を分類しない
- 書き方：草案の式4
- 混同注意：[残留ズレ](#^residual-deviation) $p_n$ （単位 $u$ ）そのものではなく比。[残差](#^residual) $\xi$ とは別（2026-11-16）
- 関連：[残留ズレ](#^residual-deviation)、[可逆接近分](#^reversible-ratio-part)、[残留進入項](#^residual-penetration-term)

<a id="threshold-margin"></a>
### 閾値余白（しきいちよはく）
- 英語版：[Threshold Margin](./NRA-IDE_Dictionary_EN.md#^threshold-margin) ^threshold-margin
- 記号・固定名： $m_{\theta,n}=\theta\,\tau_n-\delta_n$
- 型：語の使い分け（正典外の用語整理）。単位 $u$
- 意味：閾値 $\theta$ （ $R_{\mathrm{warn}}$ 、 $R_{\mathrm{handoff}}$ 、 $R_{\mathrm{irrev}}$ 、 $1.0$ のいずれか）に達するまでに、 $\delta$ が増え得る量。 $m_{\theta,n}\le0$ はその閾値に既に達していることを表す。次の更新で $R_{n+1}\ge\theta$ となることは、 $m_{\theta,n}\le\Delta\delta_{n+1}-\theta\,\Delta\tau_{n+1}$ と同値（ $\tau_{n+1}>0$ ）。定義元：正典に定義はない。本辞書の用語整理（草案）
- 書き方：草案の式5a・5b。 $\theta=1$ のとき $m_{1,n}=\tau_n-\delta_n=M_\tau$ に一致する
- 混同注意：
  - [残存吸収余白](#^remaining-absorption-margin) $M_\tau$ は $\theta=1$ （完全破断境界）の場合だけ。他の閾値では別の値になる（2026-11-16）
  - [残存比率余白](#^remaining-ratio-margin) $M_R=1-R$ は無次元で、 $\tau$ を掛けない（2026-11-16）
  - $\theta$ は閾値の一般記号。次元の記号の $\mathsf{\Theta}$ （熱力学温度）とは別（2026-11-16）
- 関連：[残存吸収余白](#^remaining-absorption-margin)、[残存比率余白](#^remaining-ratio-margin)、[境界接近警告点](#^warning-threshold)、[境界前人間委譲点](#^handoff-threshold)

<a id="work-quantity"></a>
### 仕事量（しごとりょう）
- 英語版：[Work](./NRA-IDE_Dictionary_EN.md#^work-quantity) ^work-quantity
- 記号・固定名： $W$ ／ `work_quantity`
- 型：補助構造量（任意、Cause-Side）
- 意味：ドメインが定義・単位・観測方法を明記した場合だけ使う任意量。定義元：AXIOMS §4.5。FORMULA §7の予約表には含めない
- 出所：Cause-Side観測、評価前に固定した変換規則
- 使ってはならない先：評価出力（ $R$ 、正規状態、不可逆ラッチ、その集約）から得ること
- 混同注意：対象状態の旧記号 $\mathcal{W}$ と装飾だけの区別になっていた。対象状態の側を $\mathsf{Phys}$ に改めた（2026-09-29）
- 受け取り方の違い【未確認】：物理の仕事（力×変位）とそのまま読まれやすい。定義はドメインが与える
- 関連：[対象状態](#^target-physical-state)

<a id="subject-target"></a>
### 自構造（じこうぞう）
- 英語版：[Subject Target](./NRA-IDE_Dictionary_EN.md#^subject-target) ^subject-target
- 記号・固定名： $(\mathrm{self})$ ／ `subject_target`
- 意味：いま評価している構造。他構造は $(i)$
- 混同注意：以前は構造名 $G$ と書いていた（FORMULA §5の $G(r)$ と字形が同じ）。案の $k$ はknee値 $k$ と衝突するため採らなかった（2026-09-29）
- 関連：[他構造](#^other-target)

<a id="fact"></a>
### 事実（じじつ）
- 英語版：[Fact](./NRA-IDE_Dictionary_EN.md#^fact) ^fact
- 型：語の使い分け（真偽の軸。層ではない）
- 意味：本当にそうであるか、という真偽を問う語。対になるのは虚構・誤認・うわさ・推測。存在・事象・数値のどの層にもかかる。定義元：正典に定義はない。本辞書の用語整理（利用者提示、2026-11-12）
- 書き方：「その事象は事実か」「その数値は事実か」のように、対象と組にして書く。記録であること、数値であることは、事実でないことを意味しない。計算が正しい平均値は事実だが、[事象](#^event)ではない
- 混同注意：判断経路・三段構成の一次稿（2026-11-12 19:04）で「事実・事象」と一括して書き、真偽の問い（事実）と発生の問い（事象）が混ざっていた。記録であること・数値であることを、事実でないことの理由に読める書き方もあった（2026-11-12）
- 受け取り方の違い【確認済み】：訳語は fact（利用者確認、2026-11-12）
- 関連：[事象](#^event)、[実在](#^reality)、[存在](#^existence)

<a id="event"></a>
### 事象（じしょう）
- 英語版：[Event](./NRA-IDE_Dictionary_EN.md#^event) ^event
- 型：語の使い分け（第二層：発生を切り出したもの）
- 意味：発生・生起を、分析・処理の対象として切り出した出来事。NRA-IDEが扱うのは、実在の中で起きた事象（実在の事象）で、分離・融合・破断・付加・除去がこれにあたる。確率論の事象や架空の出来事のように、実在しない事象もある。事象は[現象](#^phenomenon)に含まれず、現象も事象に含まれない。重なりのある別の見方である。数値化が難しく、起きている事象の全体を一つの数値では表せない。定義元：正典に定義はない。本辞書の用語整理（利用者提示、2026-11-12）。正典の[観測事象](#^observation-event)（型：事象の記録）は、事象を処理の対象として切り出したものという用法に合う
- 書き方：実在の事象の話か、その記録（観測事象）の話かを書き分ける。平均値・統計・推論は事象ではない
- 混同注意：
  - 判断経路・三段構成の一次稿（2026-11-12 19:04）が「事象≠記録」と対立させていたが、問うべきは記録か事象かではなく、その事象が事実か（2026-11-12）
  - 10・20・30の平均20を、一回の事象として扱う誤り。平均20は事実だが、どこかの時点・対象で「20」という発生が起きたわけではない（2026-11-12）
  - 事象を実在の中の発生に限り、現象を事象の下位に置く樹形図にしていた。事象は実在の外にもあり（確率論の事象・架空の出来事）、現象は事象に含まれない（虹・超伝導現象・社会現象）。重なりのある別の見方として、集合図に改めた（2026-11-13）
- 受け取り方の違い：
  - 【確認済み】訳語は event（利用者確認、2026-11-12）
  - 【未確認】情報学のイベント（イベントオブジェクト、Event Sourcing）と読まれやすい。ここでは実在の中の発生を指す
- 関連：[観測事象](#^observation-event)、[現象](#^phenomenon)、[事実](#^fact)、[経路履歴](#^event-history)

<a id="reality"></a>
### 実在（じつざい）
- 英語版：[Reality](./NRA-IDE_Dictionary_EN.md#^reality) ^reality
- 型：語の使い分け（[存在](#^existence)の中の狭い範囲）
- 意味：物理的・客観的に本物としてあること。あるかないかの状態そのもの。[存在](#^existence)より狭く、実在以外の存在（数・式・平均・推論・概念）がある。定義元：正典に定義はない。本辞書の用語整理（利用者提示、2026-11-12）
- 書き方：英語は reality。actuality（現実性・実際性）は使わない。物理的に本物として起きたこと・あることを言うときに使う
- 混同注意：
  - 英訳案に actuality を当てかけた。actuality は reality と区別される別の専門概念（現実性・実際性）で、実在の訳語ではない（2026-11-12）
  - 実在以外の存在（数値・平均・推論）を、実在の事象として扱う誤り（2026-11-12）
  - 「存在するが実在しない」と書いたこと。日常の日本語では「実在する」は「実際に存在する」に近く、矛盾に読める。「存在するが、物理的な実在ではない」「実在以外の存在」と書く（2026-11-13）
- 受け取り方の違い：
  - 【確認済み】訳語は reality（利用者確認、2026-11-12）
  - 【未確認】英語の reality は日本語の「現実」も含むため、[現実](#^situation-at-hand)の意味で使うと衝突する
- 関連：[存在](#^existence)、[事象](#^event)、[現実](#^situation-at-hand)

<a id="effective-thickness"></a>
### 実効厚み（じっこうあつみ）
- 英語版：[Effective Thickness](./NRA-IDE_Dictionary_EN.md#^effective-thickness) ^effective-thickness
- 記号： $\tau_n$
- 意味：一次式で使う、時点 $n$ の構造全体の厚み。構造要素の付加がない限り増えない。定義元：FORMULA §0.5.4
- 関連：[吸収厚み](#^absorption-thickness)、[側別有効ゲート幅](#^side-specific-gate-width)

<a id="dominant-side"></a>
### 支配側（しはいがわ）
- 英語版：[Dominant Side](./NRA-IDE_Dictionary_EN.md#^dominant-side) ^dominant-side
- 記号・固定名： $D$ ／ `dominant_side`
- 型：補助出力
- 意味：側別比の大きい方。定義元：FORMULA §4.6
- 混同注意：評価宣言を $\mathcal{D}$ と書いて、字体だけで区別していた。評価宣言を $\mathsf{Decl}$ に改めた（2026-09-29）

<a id="projection"></a>
### 射影（しゃえい）
- 英語版：[Projection](./NRA-IDE_Dictionary_EN.md#^projection) ^projection
- 記号： $\Pi$
- 意味：現在の境界状態で許されたEffect-Side内容だけを選ぶ操作。可逆な写像ではない。定義元：SANDWICH_ARCH §8.2
- 関連：[逆射影](#^inverse-projection)、[射影規則](#^observation-projection-rule)

<a id="observation-projection-rule"></a>
### 射影規則（しゃえいきそく）
- 英語版：[Observation Projection Rule](./NRA-IDE_Dictionary_EN.md#^observation-projection-rule) ^observation-projection-rule
- 記号・固定名： $\sigma$ ／ `observation_projection_rule`
- 型：写像（評価前に固定）
- 意味：観測値を、基準状態から宣言した破断方向へ測ったズレへ移す規則。 $\delta_n=\sigma(o_n)$ 。定義元：FORMULA §0.5.2
- 混同注意：SANDWICHの射影 $\Pi$ とは別物（2026-09-29）
- 関連：[射影](#^projection)

<a id="instantaneous-classification"></a>
### 瞬間分類（しゅんかんぶんるい）
- 英語版：[Instantaneous Classification](./NRA-IDE_Dictionary_EN.md#^instantaneous-classification) ^instantaneous-classification
- 記号・固定名： $\mathrm{Class}(R)$ ／ `instantaneous_classification`
- 意味：有効な $R$ の区間による正典の分類（ラッチを反映する前）
- 混同注意：以前は $C_0(R)$ と書いていた（2026-09-29）
- 関連：[状態区分](#^target-state)

<a id="target-state"></a>
### 状態区分（じょうたいくぶん）
- 英語版：[Target Boundary State](./NRA-IDE_Dictionary_EN.md#^target-state) ^target-state
- 記号・固定名： $\mathsf{State}_n$ ／ `target_state`（値：`PERMIT`・`BOUNDARY_WARNING`・`HANDOFF_REQUIRED`・`IRREVERSIBLE_TRANSITION`・`RUPTURE_BOUNDARY`）
- 型：正規状態
- 意味：有効な $R$ とラッチから決まる状態。定義元：AXIOMS §9〜§11.1
- 混同注意：以前は $Q_n$ と書いていた（可逆成分 $q_n$ と大小だけの区別）（2026-09-29）
- 関連：[瞬間分類](#^instantaneous-classification)、[不可逆ラッチ](#^irreversible-latch)

<a id="external-constraint"></a>
### 制約（せいやく）
- 英語版：[Constraint](./NRA-IDE_Dictionary_EN.md#^external-constraint) ^external-constraint
- 記号・固定名： $C$ ／ `external_constraint`
- 型：補助構造量（Cause-Side）
- 意味：対象構造へ外部から加わる負荷・拘束・環境条件。時点の値 $C_n$ を持つ量で、観測 $o_n$ の成分。何を $C$ とするか（種類・出所・単位・換算規則）は評価宣言に語で書く。定義元：AXIOMS §4.5、FORMULA §7
- 出所：Cause-Side観測、評価前に固定した変換規則
- 使ってはならない先：評価出力（ $R$ 、正規状態、不可逆ラッチ、その集約）から得ること。蓄積ズレ・吸収厚みへの直接の計上（計上は $a_n$ ・ $\Delta p_n$ ・ $\Delta\lambda_n$ のいずれか一つ）
- 混同注意：
  - 構成の旧記号 $\mathcal{C}_n$ と装飾だけの区別になっていた。構成の側を $\mathsf{Active}_n$ に改めた（2026-09-29）
  - 一般語の「制約（条件）」と区別する。例えば「 $\tau_{\mathrm{restored}}<\tau_0$ という制約」は条件の意味（2026-09-29）
  - $C$ は条件、[作用](#^applied-action) $a_n$ は計上された作用。 $\delta$ ・ $\tau$ へ計上されるのは $a_n$ ・ $\Delta p_n$ ・ $\Delta\lambda_n$ のどれか一つで、 $C$ は計上先にならない。同じ因子（温度など）が $C$ と $a_n$ の両方に現れても二重計上ではない（2026-09-30）
- 受け取り方の違い【未確認】：英語の constraint は最適化の制約条件と読まれやすい。ここでは外部から加わる負荷
- 関連：[作用](#^applied-action)、[構成](#^active-elements)、[評価宣言](#^evaluation-declaration)

<a id="transition-phase"></a>
### 遷移位相（せんいいそう）
- 英語版：[Transition Phase](./NRA-IDE_Dictionary_EN.md#^transition-phase) ^transition-phase
- 記号・固定名： $\mathrm{Phase}$ ／ `transition_phase`
- 型：補助構造量（Cause-Side、内部状態）
- 意味：対象構造が遷移のどの段階にあるかを示す内部状態。Cause-Sideに由来する遷移規則で更新する。定義元：AXIOMS §4.5
- 出所：Cause-Side観測、評価前に固定した変換規則
- 使ってはならない先：空間座標・モデルが生成した埋め込みとして読むこと。評価出力から得ること
- 書き方：綴りで $\mathrm{Phase}$ と書く。 $\varphi$ ・ $\phi$ は使わない
- 混同注意：案では $\varphi$ と書いていたが、FORMULA §5.1の補助計算項 $\Phi(x)$ と大小だけの区別になるため改めた（2026-09-29）
- 受け取り方の違い【未確認】：英語の phase は物質の相や波の位相と読まれやすい。ここでは遷移の段階
- 関連：[構造連続性](#^structural-continuity)

<a id="declared-thickness"></a>
### 宣言厚み（せんげんあつみ）
- 英語版：[Declared Thickness](./NRA-IDE_Dictionary_EN.md#^declared-thickness) ^declared-thickness
- 記号・固定名： $\tau_0$ ／ `initial_tau`（参照実装 `DynamicTauEngine` の引数）
- 型・単位：構造量（Cause-Side）、 $u$
- 意味：評価開始時（遷移前）の構造全体の吸収厚み。要素が複数なら $\tau_0=\mathrm{Comp}_\tau\bigl((\tau^{[e]}_0)_{e\in\mathsf{Active}_0}\bigr)$ 。定義元：AXIOMS §7（初期吸収厚み）・§8（基準吸収厚み）、FORMULA §0.5.1・§0.5.4
- 混同注意：「要素が一つの場合だけの特殊形」と書いたのは正典と食い違っていた（2026-09-29）
- 関連：[吸収厚み](#^absorption-thickness)、[復元後の吸収厚み](#^restored-thickness)

<a id="declaration-misfit"></a>
### 宣言不適合（せんげんふてきごう）
- 英語版：[Declaration Misfit](./NRA-IDE_Dictionary_EN.md#^declaration-misfit) ^declaration-misfit
- 型：語の使い分け（正典外の用語整理）。判定の結果
- 意味：値は確定しているが、 $q_n<0$ 、 $\Delta p_n<0$ 、 $\Delta\lambda^{[e]}_n<0$ のいずれかとなる状態。宣言した $\sigma$ または $\mathsf{Alloc}$ が対象に合っていないことを示す。定義元：FORMULA §0.5.3（ $q_n\ge0$ を満たさないことは、宣言が対象に合っていないことを示す）。語は本辞書の用語整理
- 書き方：説明用拡張式体系の第0段、直下式の35・94
- 混同注意：
  - データが不正・不明の場合（[告白](#^confession)）とは別。どちらかの判定は外部の判断者が行う（2026-11-18）
  - 新しい $\sigma$ ・ $\mathsf{Alloc}$ は、Cause-Side測定で定める。評価出力 $R$ や正規状態から定めない（[逆導出](#^reverse-derivation)）（2026-11-18）
- 受け取り方の違い【未確認】：「不適合」を、対象や測定の欠陥と読みやすい。ここでは、宣言（規則）が対象に合っていないことを指す
- 関連：[告白](#^confession)、[射影規則](#^observation-projection-rule)、[分解規則](#^event-allocation-rule)、[評価宣言](#^evaluation-declaration)

<a id="side-specific-gate-width"></a>
### 側別有効ゲート幅（そくべつゆうこうげーとはば）
- 英語版：[Side-Specific Effective Gate Width](./NRA-IDE_Dictionary_EN.md#^side-specific-gate-width) ^side-specific-gate-width
- 記号・固定名： $\tau_{\mathrm{upper}}$ 、 $\tau_{\mathrm{lower}}$ ／ `tau_upper`・`tau_lower`
- 型：計器（二次式だけで使う）
- 意味：増減してよい。基礎吸収厚みの自然回復を意味しない。定義元：FORMULA §4.4
- 使ってはならない先：形状変換関数へ評価出力（ $R$ 系）を入れること
- 関連：[実効厚み](#^effective-thickness)

<a id="existence"></a>
### 存在（そんざい）
- 英語版：[Existence](./NRA-IDE_Dictionary_EN.md#^existence) ^existence
- 型：語の使い分け（第一層：最も広い概念）
- 意味：物理・数学・観念・過去・未来を含む上位概念。量子学や仏教のレベルで広い（利用者回答、2026-11-12）。[実在](#^reality)を含み、実在の外にも存在がある（実在以外の存在）。律環公理「存在は生成である。」の存在はこの広い意味で読む。定義元：AXIOMS §2（存在は静的実体ではなく、履歴を伴って連続する生成である）。範囲は利用者回答による
- 書き方：実在（物理的に本物としてあること）とは書き分ける。数・式・概念・推論・過去は、存在するが、物理的な実在ではない（実在以外の存在）
- 混同注意：存在を実在と同じ範囲で読むと、数・式・概念・過去が存在でなくなる。判断経路・三段構成の二次稿（2026-11-12）で「実在以外の存在」の区分を立てて整理した（2026-11-12）
- 受け取り方の違い【確認済み】：訳語は existence（利用者確認、2026-11-12）
- 関連：[実在](#^reality)、[事実](#^fact)

<a id="target-physical-state"></a>
### 対象状態（たいしょうじょうたい）
- 英語版：[Target Physical State](./NRA-IDE_Dictionary_EN.md#^target-physical-state) ^target-physical-state
- 記号・固定名： $\mathsf{Phys}^{(\mathrm{self})}_n$ ／ `target_physical_state`
- 型：状態の記録
- 意味：対象の物理状態 $(q_n,p_n,(\lambda^{[e]}_n)_{e\in\mathsf{Active}_n})$ 。評価状態（ラッチ）と経路履歴は含まない
- 出所：観測された物理的事象、対象の物理法則
- 使ってはならない先：評価出力の読み戻し（自構造・他構造とも）
- 混同注意：
  - 対象状態へ入るのは観測された物理的事象だけ。物理状態・評価状態・経路履歴を混ぜない（2026-09-29）
  - 以前は $\mathcal{W}^{(\mathrm{self})}_n$ と書いていた。AXIOMS v2.4の仕事量 $W$ と装飾だけの区別になったため改めた（2026-09-29）
  - 不可逆の前に現れる兆候を「可視化」「見える」とだけ書いていた。音・振動・手応え・計器の値なども観測できる物理的事象である。「見える・聞こえる・触れて分かる・計器に出る」など、観測できる物理的事象と書く（2026-10-22）。「可視化」は、画面や図として出力する意味（Effect-Sideの表示）に限って使う
- 関連：[評価状態](#^evaluation-state)、[経路履歴](#^event-history)

<a id="ledger-record-fields"></a>
### 台帳記録欄（だいちょうきろくらん）
- 英語版：[Ledger Record Fields](./NRA-IDE_Dictionary_EN.md#^ledger-record-fields) ^ledger-record-fields
- 記号・固定名： `declaration_id` ・ `event_history` ・ `target_physical_state` ・ `evaluation_state` ・ `uncarried_remainder` ・ `required_unknowns` ・ `declared_out_of_scope`
- 型：語の使い分け（正典外の用語整理）。記録
- 意味：更新番号 $n$ ごとに、評価宣言・経路履歴・対象状態・評価状態・持ち越さない残差・必須不明・対象外を、1つの数値に混ぜずに別々に保持する名前付きの欄。定義元：正典に定義はない。[判定用十分状態](#^decision-sufficient-state)の拡張記録として本辞書で整理する
- 混同注意：判定用十分状態 $Z_n$ そのものではない。 $Z_n$ は物理状態と評価状態の組で、台帳記録欄は、それに経路履歴・残差・不明を並べた記録である（2026-11-18）
- 受け取り方の違い【未確認】：「台帳」を会計の帳簿と読むと、金額の収支記録に見えやすい。ここでは、単位 $u$ の量と、不明・残差を別の欄に残す記録を指す
- 関連：[判定用十分状態](#^decision-sufficient-state)、[経路履歴](#^event-history)、[残差](#^residual)、[観測不能](#^not-observable)

<a id="other-target"></a>
### 他構造（たこうぞう）
- 英語版：[Other Target](./NRA-IDE_Dictionary_EN.md#^other-target) ^other-target
- 記号・固定名： $(i)$ ／ `other_target_index`
- 意味：影響を与える他の構造、または部分構造。他構造の観測された物理状態は自構造の観測事象として入る。他構造の評価出力は、自構造の監査・構造証言での記録、安全側の計器入力、事前固定の物理制御の指令に使え、自構造の対象状態へは入らない
- 関連：[自構造](#^subject-target)

<a id="accumulated-deviation"></a>
### 蓄積ズレ（ちくせきずれ）
- 英語版：[Accumulated Deviation](./NRA-IDE_Dictionary_EN.md#^accumulated-deviation) ^accumulated-deviation
- 記号・固定名： $\delta$ ／ `delta`（出力 `observed_delta`）
- 型・単位：構造量（Cause-Side）、 $u$
- 意味：評価前に固定した基準状態から、宣言した破断方向へ測ったズレ。可逆成分と残留ズレから成る。基準を動かさずに測ることで履歴を伴う。定義元：AXIOMS §4・§5、FORMULA §1
- 使ってはならない先：Effect-Side由来の値による更新（逆導出A）
- 混同注意：「 $\delta$ は単なる瞬間値ではない」と「作用を除けば減る可逆成分を含む」の関係が正典になかった（v2.2で定めた。2026-09-28）
- 受け取り方の違い【未確認】：英語の deviation は統計の偏差（standard deviation）と読まれやすい。日本語の「ズレ」は日常の言葉として軽く読まれやすい
- 関連：[可逆成分](#^reversible-deviation)、[残留ズレ](#^residual-deviation)、[基準状態](#^reference-state)

<a id="out-of-domain"></a>
### 定義域外（ていぎいきがい）
- 英語版：[Out of Domain](./NRA-IDE_Dictionary_EN.md#^out-of-domain) ^out-of-domain
- 記号・固定名： $\emptyset$ ／ `OUT_OF_DESCRIPTION_DOMAIN`（出力 `status`）
- 意味： $\tau=0$ のとき。 $R$ は定義できない。定義元：AXIOMS §1・§6・§10.7
- 書き方： $\emptyset$ はこのリポジトリでは「定義域外」の意味。空集合の意味では使わず、「空」は語で書く
- 使ってはならない先： $R$ を無限大へ置き換えること、RUPTURE_BOUNDARYへの読み替え
- 混同注意：離散の更新では、 $\lambda$ が一度で1に達すると直前の $R$ が1未満でも定義域外になる（2026-09-28）
- 関連：[完全破断境界](#^complete-rupture-boundary)

<a id="double-fluctuation"></a>
### 二重ゆらぎ（にじゅうゆらぎ）
- 英語版：[Double Fluctuation](./NRA-IDE_Dictionary_EN.md#^double-fluctuation) ^double-fluctuation
- 記号・固定名： $d\delta/dt>0\land d\tau/dt<0$ （離散時間は $\Delta\delta_n>0\land\Delta\tau_n<0$ ）／入力 `d_delta_dt`・`d_tau_dt`、出力 `DETECTED`・`NOT_DETECTED`・`NOT_OBSERVABLE`
- 型・単位：評価出力（検出結果）。入力はCause-Sideの変化率。参照実装とAXIOMS §10.2が出力欄として扱う（AXIOMS §14が明示する評価出力は、 $R$ ・正規状態・不可逆ラッチ）
- 意味：同一の評価対象で、蓄積ズレ $\delta$ の増加と吸収厚み $\tau$ の減少が同時に成り立つこと。二次式（二重ゆらぎ式）の正規の検出条件で、二次式の全体ではない。定義元：AXIOMS §5、FORMULA §4・§4.7
- 出所：直接観測、または評価前に固定した微分・差分規則
- 使ってよい先：境界接近の警告（BOUNDARY_WARNING）で開示する項目、構造証言、監査
- 使ってはならない先：正規状態の直接の分類・置き換え（状態区分は $R$ の閾値で行う。AXIOMS §5・§10）、 $R$ の再定義（AXIOMS §5）、同じ評価対象の計器（逆導出B）
- 書き方：出力欄は常に含める。観測できないときは `NOT_OBSERVABLE` と欠損理由を出し、安定・安全とも、CONFESSIONとも読まない（AXIOMS §10.2）。成立すれば $R$ は増加するが、 $R$ の増加から成立は導けない（FORMULA §4.7 の解説：進入項と縮小項）
- 混同注意：
  - 10月の論文系列で、手法名「二重揺らぎ名目計算」（SPSAの摂動とショットノイズ）が同名になっていた。「少数ショットSPSA名目計算」に改めた（2026-10-22）
  - $R$ の増加傾向より早く境界接近を知らせる、と期待していた。予備的な計算では同時点で、働いたのは両側の悪化の区別だった（2026-10-23）
- 受け取り方の違い【未確認】：英語の fluctuation は、ランダムな変動やノイズと読まれやすい。ここでは、二つの定義量が決まった向きに同時に変化すること。正典の英語では、式は Dual-Fluctuation Formula、検出条件は Double-Fluctuation Detection Condition と書かれている（FORMULA §4・§4.7）
- 関連：[蓄積ズレ](#^accumulated-deviation)、[吸収厚み](#^absorption-thickness)、[境界接近比](#^boundary-approach-ratio)、[観測不能](#^not-observable)

<a id="decision-sufficient-state"></a>
### 判定用十分状態（はんていようじゅうぶんじょうたい）
- 英語版：[Decision-Sufficient State](./NRA-IDE_Dictionary_EN.md#^decision-sufficient-state) ^decision-sufficient-state
- 記号・固定名： $Z_n$ ／ `decision_sufficient_state`
- 型：名前付きの欄を持つ記録
- 意味：次の分類を決めるのに十分な状態。欄は `residual_deviation`、`active_elements`（各要素の `declared_tau`・`degradation_fraction`・必要なら `domain_memory`）、`irreversible_latched`、必要なら `reversible_state`・`domain_global_memory`
- 書き方：位置で並べる組にしない。更新規則はラッチを除く物理状態だけを入力にする
- 混同注意： $(p,\lambda,\ell)$ の組では、要素を複数にしたときに足りなかった（2026-09-29）。更新規則の入力にラッチが入る形にしていた（2026-09-29）
- 関連：[経路履歴](#^event-history)

<a id="evaluation-output"></a>
### 評価出力（ひょうかしゅつりょく）
- 英語版：[Evaluation Output](./NRA-IDE_Dictionary_EN.md#^evaluation-output) ^evaluation-output
- 記号・固定名： $\mathsf{Out}^{(\mathrm{self})}_n$ ／ `evaluation_output`
- 意味： $R$ 、正規状態、不可逆ラッチ。Cause-Side観測でもEffect-Side生成物でもない。Cause-Side入力から事前固定規則で計算した出力。定義元：AXIOMS §14（側別比を含めるのは導出文書の読み）
- 使ってよい先：監査、構造証言、状態分類、事前固定された物理制御の指令。他の評価対象の閾値・有効ゲート幅へは安全側で閉路がない場合に限る
- 使ってはならない先：同じ評価対象の計器（逆導出B）、対象状態
- 書き方：以前は $\mathcal{Y}^{(\mathrm{self})}_n$ と書いていた。衝突はないが、P9の三区分（対象状態・計器・評価出力）の書き方を揃えるため改めた（2026-09-29）
- 混同注意：使ってよい先を「閾値・ゲートと物理制御にだけ」と狭く書いた（2026-09-29）
- 関連：[境界接近比](#^boundary-approach-ratio)、[逆導出](#^reverse-derivation)

<a id="evaluation-state"></a>
### 評価状態（ひょうかじょうたい）
- 英語版：[Evaluation State](./NRA-IDE_Dictionary_EN.md#^evaluation-state) ^evaluation-state
- 意味：不可逆ラッチなど、評価出力として保持するもの。対象の物理状態とも経路履歴とも別
- 関連：[不可逆ラッチ](#^irreversible-latch)、[対象状態](#^target-physical-state)

<a id="evaluation-snapshot"></a>
### 評価スナップショット（ひょうかすなっぷしょっと）
- 英語版：[Evaluation Snapshot](./NRA-IDE_Dictionary_EN.md#^evaluation-snapshot) ^evaluation-snapshot
- 意味：一つの評価で固定する、対象・更新権限・出所・単位・時刻・変換規則・閾値規則の組。新しい権限あるCause-Side観測は、次のスナップショットを更新できる。定義元：FORMULA §6、AXIOMS §14
- 書き方：新しい観測で宣言厚みが変わる場合は、評価中の増加として扱わず、次の評価スナップショットとして宣言し直す
- 混同注意：「構造が変化した」と書くと「変質」、「測定し直し」と書くと「過去の訂正」と読まれる。「次の評価スナップショット」と書く（2026-09-29）
- 関連：[評価宣言](#^evaluation-declaration)

<a id="evaluation-declaration"></a>
### 評価宣言（ひょうかせんげん）
- 英語版：[Evaluation Declaration](./NRA-IDE_Dictionary_EN.md#^evaluation-declaration) ^evaluation-declaration
- 記号・固定名： $\mathsf{Decl}$ ／ `evaluation_declaration`
- 型：宣言（評価前に固定）
- 意味：計算開始前に固定する約束の組。必須要素は、評価対象と破断様式、単位、観測の種類と出所、閾値、欠測・観測不能の処理、基準状態、射影規則、分解規則、宣言厚み、合成規則。任意要素は、評価の系列と構造連続性 $\omega$ との対応づけ、外部条件（制約 $C$ ）の同定。定義元：FORMULA §0.5.1
- 混同注意：以前は $\mathcal{D}$ と書いていた（支配側 $D$ と字体だけの区別）（2026-09-29）
- 関連：[評価スナップショット](#^evaluation-snapshot)

<a id="irreversible-threshold"></a>
### 不可逆遷移開始点（ふかぎゃくせんいかいしてん）
- 英語版：[Irreversible Transition Onset](./NRA-IDE_Dictionary_EN.md#^irreversible-threshold) ^irreversible-threshold
- 記号・固定名： $R_{\mathrm{irrev}}$ ／ `r_irrev`（出力 `thresholds.R_irrev`）
- 型：計器（閾値）
- 意味：元の構造状態へ戻れない不可逆遷移へ入る点。 $R_{\mathrm{handoff}}<R_{\mathrm{irrev}}<1.0$ 。定義元：AXIOMS §9・§10.4

<a id="irreversible-latch"></a>
### 不可逆ラッチ（ふかぎゃくらっち）
- 英語版：[Irreversible Latch](./NRA-IDE_Dictionary_EN.md#^irreversible-latch) ^irreversible-latch
- 記号・固定名： $\ell_n$ ／ `irreversible_latched`
- 型：評価状態（真偽）
- 意味：一度 $R_{\mathrm{irrev}}$ に達したら、自動では解除しない。 $\ell_n=\ell_{n-1}\lor\mathbf{1}\{R_n\ge R_{\mathrm{irrev}}\}$ 。定義元：AXIOMS §10.4
- 書き方：固定名は `irreversible_latched`（`irreversible_latch` ではない）
- 混同注意：補修や付加で自動解除しない。宣言し直すときは、前の評価でラッチがかかっていたことを新しい宣言に書く（2026-09-29）。物理法則の入力にしない（2026-09-29）。入力が不明になっても解除しない。ラッチの値の不明を「ラッチなし」と読まない（2026-12-24）
- 受け取り方の違い【未確認】：英語の latch は電子回路のラッチ（リセットできる）と読まれやすい
- 関連：[不可逆遷移開始点](#^irreversible-threshold)

<a id="restoration"></a>
### 復元（ふくげん）
- 英語版：[Restoration](./NRA-IDE_Dictionary_EN.md#^restoration) ^restoration
- 意味：初期構造への復帰を主張すること。比較可能性と $\tau_{\mathrm{restored}}<\tau_0$ の双方の立証が要る。定義元：AXIOMS §8
- 混同注意：「値の復帰」「物理状態の復帰」「履歴の同一」は別の問い（導出文書 命題2）（2026-09-29）
- 関連：[復元後の吸収厚み](#^restored-thickness)

<a id="restored-thickness"></a>
### 復元後の吸収厚み（ふくげんごのきゅうしゅうあつみ）
- 英語版：[Restored Absorption Thickness](./NRA-IDE_Dictionary_EN.md#^restored-thickness) ^restored-thickness
- 記号： $\tau_{\mathrm{restored}}$
- 意味：復元を目的とする操作の後に、同一対象・同一単位・同一測定規則で評価した後継構造のうち、付加した要素を除く既存の要素の厚み。定義元：AXIOMS §8
- 混同注意：付加した要素を含む全体の厚みと読むと、補強した橋で $\tau_{\mathrm{restored}}<\tau_0$ に反してしまう（2026-09-29）

<a id="event-allocation-rule"></a>
### 分解規則（ぶんかいきそく）
- 英語版：[Event Allocation Rule](./NRA-IDE_Dictionary_EN.md#^event-allocation-rule) ^event-allocation-rule
- 記号・固定名： $\mathsf{Alloc}$ ／ `event_allocation_rule`
- 型：写像（評価前に固定）
- 意味：観測された一つの変化を、作用・残留ズレの増分・劣化度の増分の**ちょうど一つ**に計上する規則（一変化一計上）。文脈・権限・出所 $\mathrm{ctx}_n$ は計上先ではない。定義元：FORMULA §0.5.3
- 適用範囲：構造要素の付加・除去そのものは三つの計上先に含めず、構成 $\mathsf{Active}_n$ の更新と事象記録で扱う。付加・除去に伴う別個の作用・残留ズレ・劣化には一変化一計上を適用する（FORMULA §0.5.3・§0.5.4）
- 混同注意：以前は $\Lambda$ と書いていた（劣化度 $\lambda$ と大小だけの区別）（2026-09-29）
- 関連：[観測事象](#^observation-event)

<a id="branch-point"></a>
### 分岐口（ぶんきぐち）
- 英語版：[Branch Point](./NRA-IDE_Dictionary_EN.md#^branch-point) ^branch-point
- 型：語の使い分け（正典外の用語整理）。手順の構造
- 意味：直下式の経路で、通常の計算から外れる分岐。各分岐は定めた1つの終端へ一方向に進み、元の経路へ戻らない。分岐ごとに、不明・不適合の残し場所を持つ。定義元：正典に定義はない。本辞書の用語整理
- 書き方：説明用拡張式体系の第0段、直下式の90〜94
- 混同注意：「出口」と書くと、終端が1つしかないように読める。分岐口は分岐の入口を指し、複数あってよい。個々の分岐は、内側の扱いで収まれば、その分岐だけを削除できる（2026-11-18）
- 受け取り方の違い【未確認】：英語の branch は、プログラムの条件分岐と読まれやすい。ここでは、通常の計算の外へ出る分かれ道を指す
- 関連：[告白](#^confession)、[観測不能](#^not-observable)、[定義域外](#^out-of-domain)

<a id="evaluation-archive"></a>
### 保管記録（ほかんきろく）
- 英語版：[Evaluation Archive](./NRA-IDE_Dictionary_EN.md#^evaluation-archive) ^evaluation-archive
- 記号・固定名： $\mathsf{Archive}$ ／ `evaluation_archive`
- 意味：終了した評価の記録の列。書き換えない
- 混同注意：以前は $\mathcal{A}$ と書いていた（例の光合成速度 $A$ と字体だけの区別）（2026-09-29）

<a id="repair"></a>
### 補修（ほしゅう）→ [構造要素の付加](#^structural-element-addition)を見よ
- 英語版：[Repair](./NRA-IDE_Dictionary_EN.md#^repair) ^repair
- 日常の言葉としては使ってよい。式の上では「補修材という要素の付加」として扱い、既存要素の劣化度は減らない
- 混同注意：「補修回復分 $\eta$ 」として劣化度を差し引く書き方をやめた（2026-09-29）

<a id="replenishment"></a>
### 補充（ほじゅう）→ [構造要素の付加](#^structural-element-addition)を見よ
- 英語版：[Replenishment](./NRA-IDE_Dictionary_EN.md#^replenishment) ^replenishment
- 正規語ではない。AXIOMS v2.2までの「外部補充」「外生補充」「外生的な補充操作」は、v2.3で「構造要素の付加」に改めた
- 混同注意：既存の厚みが戻ると読める（2026-09-29）

<a id="suppression-rule"></a>
### 抑止規則（よくしきそく）
- 英語版：[Suppression Rule](./NRA-IDE_Dictionary_EN.md#^suppression-rule) ^suppression-rule
- 記号・固定名： $\mathsf{Suppress}_j$ ・ $\mathsf{Suppress}^{(i)}_n$
- 型：語の使い分け（正典外の細部規則）。評価宣言の要素
- 意味：正典のFail-Closedに、抑止を追加する細部規則。評価前に[評価宣言](#^evaluation-declaration) $\mathsf{Decl}_j$ へ固定する。自律処理の許可は、[状態区分](#^target-state)が委譲点未満で、かつこの規則が成立していないことを条件とする。定義元：正典に定義はない。本辞書の用語整理（説明用拡張式体系の式5.3）
- 使ってよい範囲：抑止を追加することだけ。正典が抑止する状態を解除・緩和してはならない（一方向の原則）
- 混同注意：正典の状態名ではない。運用原則のFail-Closedそのものとも別（2026-11-18）
- 関連：[評価宣言](#^evaluation-declaration)、[状態区分](#^target-state)

<a id="cumulative-balance-equation"></a>
### 累積収支式（るいせきしゅうししき）
- 英語版：[Cumulative Balance Equation](./NRA-IDE_Dictionary_EN.md#^cumulative-balance-equation) ^cumulative-balance-equation
- 記号・固定名： $m_{\theta,n}=m_{\theta,0}-\sum_{j=1}^{n}\Delta q_j-\sum_{j=1}^{n}\Delta p_j+\theta\sum_{j=1}^{n}\Delta\tau^{\mathrm{deg}}_j+\theta\sum_{j=1}^{n}\Delta\tau^{\mathrm{comp}}_j$
- 型：語の使い分け（正典外の用語整理）。単位 $u$
- 意味：基点 $n=0$ の[閾値余白](#^threshold-margin)から、4つの寄与（可逆成分の前後差・残留増分・旧構成の厚みの変化・構成更新）の累積を差し引いて、現在の余白を表す式。定義元：正典に定義はない。本辞書の用語整理（説明用拡張式体系の第3式）
- 使ってよい範囲： $j=1,\dots,n$ のすべての回で、内訳が計算できた場合に限る
- 混同注意：両端の差だけにまとめて、途中の回を消さない。途中の回に[不可逆ラッチ](#^irreversible-latch)がかかっていた事実が消える（2026-11-18）
- 関連：[閾値余白](#^threshold-margin)、[経路履歴](#^event-history)、[不可逆ラッチ](#^irreversible-latch)

<a id="degradation-contraction-term"></a>
### 劣化縮小項（れっかしゅくしょうこう）
- 英語版：[Degradation Contraction Term](./NRA-IDE_Dictionary_EN.md#^degradation-contraction-term) ^degradation-contraction-term
- 記号・固定名： $R_{n-1}(-\Delta\tau^{\mathrm{deg}}_n)/\tau_n$
- 型：語の使い分け（正典外の用語整理）。無次元
- 意味：一次式の増分のうち、構成を $n-1$ のまま保った場合の厚みの変化 $\Delta\tau^{\mathrm{deg}}_n\le0$ （劣化度の増加による）による分。符号は0以上。評価中は戻せない。定義元：正典に定義はない。本辞書の用語整理（草案）。「縮小項」は FORMULA §4.7 の解説の語
- 書き方：増分分解（草案の式3）の第三項。 $\Delta\tau^{\mathrm{deg}}_n=\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_{n-1}}\bigr)-\tau_{n-1}$ 。上付きの deg はラベルで、立体で書く（0.5）。劣化度 $\lambda$ の斜体は使わない
- 混同注意：構造要素の付加・除去による厚みの変化は含まない。それは[構成変化項](#^composition-term)（2026-11-16）
- 関連：[劣化度](#^degradation-fraction)、[実効厚み](#^effective-thickness)、[構成変化項](#^composition-term)

<a id="degradation-fraction"></a>
### 劣化度（れっかど）
- 英語版：[Degradation Fraction](./NRA-IDE_Dictionary_EN.md#^degradation-fraction) ^degradation-fraction
- 記号・固定名： $\lambda^{[e]}_n$ ／ `element_degradation_fraction`（要素が一つの場合は $\lambda_n$ ）
- 型：対象状態（無次元、 $0\le\lambda\le1$ ）
- 意味：要素の厚みが失われた割合。 $\tau^{[e]}_n=(1-\lambda^{[e]}_n)\tau^{[e]}_0$ 。評価中に減らない。定義元：FORMULA §0.5.4
- 書き方：一般の式では要素ごとの $\lambda^{[e]}_n$ を使い、 $\lambda_n$ は要素が一つの式だけで使う
- 混同注意：要素を複数にした後も、単一要素の $\lambda_n$ ・ $\tau_0$ を全体の状態として使い続け、一次式・補題・命題5へ波及した（2026-09-29）
- 関連：[構造要素](#^structural-element)

---

## 2. 記号の部

### 2.1 ラテン文字

| 記号 | 見出し |
|---|---|
| $a_n$ | [作用](#^applied-action) |
| $\mathsf{Active}_n$ | [構成](#^active-elements) |
| $C$ 、 $C_n$ | [制約](#^external-constraint) |
| $\mathrm{Class}(R)$ | [瞬間分類](#^instantaneous-classification) |
| $\mathrm{Comp}_\tau$ | [合成規則](#^thickness-composition-rule) |
| $\mathrm{ctx}_n$ | 文脈・権限・出所（[分解規則](#^event-allocation-rule)） |
| $D$ | [支配側](#^dominant-side) |
| $\mathsf{Decl}$ | [評価宣言](#^evaluation-declaration) |
| $e$ | [構造要素](#^structural-element) |
| $\mathrm{entropy}$ | [エントロピー相当量](#^entropy-quantity) |
| $\mathrm{Ev}_n$ | [観測事象](#^observation-event) |
| $\mathrm{EvalGraph}^{(j)}$ | 展開評価グラフ（導出文書 第3部） |
| $g_p$ 、 $g^{[e]}_\lambda$ | 残留ズレ・要素の劣化の増分則（物理法則。評価出力を入力にしない） |
| $\mathsf{Gauge}^{(\mathrm{self})}$ | [計器](#^evaluation-gauge) |
| $\mathsf{History}_n$ | [経路履歴](#^event-history) |
| $M_R$ 、 $M_\tau$ | [残存比率余白](#^remaining-ratio-margin)、[残存吸収余白](#^remaining-absorption-margin) |
| $m_{\theta,n}$ | [閾値余白](#^threshold-margin) |
| $o_n$ | [観測値](#^observation-value) |
| $\mathsf{Out}^{(\mathrm{self})}_n$ | [評価出力](#^evaluation-output) |
| $p_n$ | [残留ズレ](#^residual-deviation) |
| $\mathrm{Phase}$ | [遷移位相](#^transition-phase) |
| $\mathsf{Phys}^{(\mathrm{self})}_n$ | [対象状態](#^target-physical-state) |
| $q_n$ 、 $q^{\mathrm{temp}}_n$ | [可逆成分](#^reversible-deviation)、[一時的な可逆成分](#^temporary-reversible-deviation) |
| $R$ 、 $R_{\mathrm{target}}$ | [境界接近比](#^boundary-approach-ratio) |
| $R_{\mathrm{rev},n}$ 、 $R_{\mathrm{res},n}$ | [可逆接近分](#^reversible-ratio-part)、[残留接近分](#^residual-ratio-part)（草案の用語整理。 $R$ を再定義しない） |
| $R_{\mathrm{warn}}$ 、 $R_{\mathrm{handoff}}$ 、 $R_{\mathrm{irrev}}$ | [警告点](#^warning-threshold)、[委譲点](#^handoff-threshold)、[不可逆遷移開始点](#^irreversible-threshold) |
| $R_{\mathrm{upper}}$ 、 $R_{\mathrm{lower}}$ 、 $R_{\mathrm{dir}}$ | 側別比・側別補助集約（補助。正規 $R$ ではない。FORMULA §4.5・§4.6） |
| $S$ | [構造感度](#^structural-sensitivity) |
| $\mathsf{State}_n$ | [状態区分](#^target-state) |
| $u$ | $\delta$ と $\tau$ に共通の単位 |
| $\mathsf{Update}$ | 更新規則（導出文書 第3部） |
| $W$ | [仕事量](#^work-quantity) |
| $Z_n$ | [判定用十分状態](#^decision-sufficient-state) |

### 2.2 ギリシャ文字

| 記号 | 見出し |
|---|---|
| $\alpha_u$ 、 $\alpha_l$ | 平滑係数（FORMULA §4.2。固定名 `alpha_upper`・`alpha_lower`） |
| $\gamma$ | 減衰係数（FORMULA §5） |
| $\delta$ 、 $\delta_{\mathrm{upper}}$ 、 $\delta_{\mathrm{lower}}$ | [蓄積ズレ](#^accumulated-deviation)（側別は FORMULA §4.1） |
| $\Delta\tau^{\mathrm{deg}}_n$ 、 $\Delta\tau^{\mathrm{comp}}_n$ | [劣化縮小項](#^degradation-contraction-term)、[構成変化項](#^composition-term)（厚みの変化の二分。上付きはラベルで立体） |
| $\epsilon$ | 最小閾値・ゼロ近傍（AXIOMS §1） |
| $\theta$ | [閾値余白](#^threshold-margin)の閾値の一般記号（ $R_{\mathrm{warn}}$ 、 $R_{\mathrm{handoff}}$ 、 $R_{\mathrm{irrev}}$ 、 $1.0$ のいずれか）。次元の $\mathsf{\Theta}$ とは別 |
| $\ell_n$ | [不可逆ラッチ](#^irreversible-latch) |
| $\lambda^{[e]}_n$ 、 $\lambda_n$ | [劣化度](#^degradation-fraction) |
| $\xi$ | 残差（FORMULA §5。以前の $r$ ） |
| $\Pi$ 、 $\Pi^{-1}$ | [射影](#^projection)、[逆射影](#^inverse-projection) |
| $\rho$ | 可逆応答（導出文書 第3部） |
| $\sigma$ | [射影規則](#^observation-projection-rule) |
| $\tau$ 、 $\tau_n$ 、 $\tau_0$ 、 $\tau^{[e]}_0$ 、 $\tau_{\mathrm{restored}}$ | [吸収厚み](#^absorption-thickness)、[実効厚み](#^effective-thickness)、[宣言厚み](#^declared-thickness)、[復元後の吸収厚み](#^restored-thickness) |
| $\tau_{\mathrm{upper}}$ 、 $\tau_{\mathrm{lower}}$ | [側別有効ゲート幅](#^side-specific-gate-width) |
| $\Phi(x)$ | 補助計算項（FORMULA §5.1）。遷移位相 $\mathrm{Phase}$ とは別 |
| $\omega$ | [構造連続性](#^structural-continuity) |

### 2.3 装飾文字

現在、装飾文字の記号はない。 $\mathcal{C}_n$ ・ $\mathcal{W}^{(\mathrm{self})}_n$ ・ $\mathcal{K}^{(\mathrm{self})}$ ・ $\mathcal{Y}^{(\mathrm{self})}_n$ は、2026-09-29に $\mathsf{Active}_n$ ・ $\mathsf{Phys}^{(\mathrm{self})}_n$ ・ $\mathsf{Gauge}^{(\mathrm{self})}$ ・ $\mathsf{Out}^{(\mathrm{self})}_n$ へ改め、2.1へ移した。

### 2.4 演算子・関係（規則の対象外）

| 表示 | 意味 | 注意 |
|---|---|---|
| $\sum$ | 和 | 添字の範囲を明記する |
| $\Delta$ | 差分・増分 | **後退差分**で書く： $\Delta x_n=x_n-x_{n-1}$ （FORMULA §4.7）。導出文書は2026-09-29に後退差分へ揃えた |
| $\mathrm{d}/\mathrm{d}t$ 、 $\partial$ | 微分、偏微分 | 新しく書く場合は立体を推奨（0.5）。FORMULA §4.7・AXIOMS §5の斜体も認める |
| $\int$ 、 $\lim$ | 積分、極限 | — |
| $\to$ | 文脈で意味が変わる：極限、写像の向き、計算の経路の辺 | 経路の辺では「どの量からどの量を計算するか」 |
| $\leadsto$ | 経路が存在する（何段かを経て届く） | — |
| $\Rightarrow$ 、 $\not\Rightarrow$ 、 $\iff$ | ならば、ならばとは限らない、同値 | — |
| $\land$ 、 $\lor$ | かつ、または | ラッチの式の $\lor$ は論理和 |
| $\in$ 、 $\subseteq$ 、 $\cup$ 、 $\exists$ | 属する、部分集合、和集合、存在する | — |
| $\emptyset$ | **定義域外**（AXIOMS §1） | 空集合の意味では使わない |
| $\max$ 、 $\min$ 、 $\arg\max$ | 最大、最小、最大を与えるもの | — |
| $\lvert x\rvert$ | 絶対値 | 記録の個数には使わない（→ $\#$ ） |
| $\#$ | 記録の個数 | $\#\mathsf{History}_n$ |
| $\mathbf{1}\{\cdot\}$ | 指示関数（真なら1、偽なら0） | — |
| $\approx$ 、 $\sim$ 、 $\ll$ 、 $\gg$ | 近似、漸近的に等しい、非常に小さい・大きい | — |
| $\oplus$ | **記録列の末尾への接続** | 加算・直和・排他的論理和ではない |
| $\mathbb{R}$ 、 $\mathbb{R}_{\mathrm{finite}}$ | 実数、有限な実数 | — |
| $\boxed{\ }$ | その節の結論の式 | — |
| ∎ | 証明の終わり | — |

### 2.5 次元の記号（規則の対象外）

| 表示 | 意味 | 注意 |
|---|---|---|
| $[x]$ | 量 $x$ の次元 | — |
| $\mathsf{L}$ 、 $\mathsf{M}$ 、 $\mathsf{T}$ 、 $\mathsf{I}$ 、 $\mathsf{\Theta}$ 、 $\mathsf{N}$ 、 $\mathsf{J}$ | ISQの基本次元 | サンセリフの立体大文字（0.5） |
| $X$ 、 $T$ （FORMULA §5.2） | 状態の次元、時間の次元 | 本リポジトリの書き方として斜体を認める（0.5） |
| $[R]=1$ | 無次元 | — |

---

## 3. 固定名の部（英字順）

| 固定名 | 見出し |
|---|---|
| `active_elements` | [構成](#^active-elements) |
| `alpha_upper`・`alpha_lower` | 平滑係数（2.2） |
| `applied_action` | [作用](#^applied-action) |
| `audit_log` | 非推奨の結合表示。正規は `structural_disclosure_log` と `input_exception_log` |
| `CONFESSION` | [告白](#^confession) |
| `d_delta_dt`・`d_tau_dt` | ズレ・厚みの変化率（[二重ゆらぎ](#^double-fluctuation)。FORMULA §4.7） |
| `decision_sufficient_state` | [判定用十分状態](#^decision-sufficient-state) |
| `declared_target` | 宣言対象（FORMULA §0） |
| `delta`・`observed_delta` | [蓄積ズレ](#^accumulated-deviation) |
| `delta_upper`・`delta_lower`（引数 `current_delta_upper`・`current_delta_lower`） | 側別の蓄積ズレ（FORMULA §4.1） |
| `dominant_side` | [支配側](#^dominant-side) |
| `element_declared_tau` | 要素の宣言厚み（[構造要素](#^structural-element)） |
| `element_degradation_fraction` | [劣化度](#^degradation-fraction) |
| `element_id` | [構造要素](#^structural-element) |
| `entropy_export` | 離散遷移で持ち越さない残差（[エントロピー相当量](#^entropy-quantity)の書き方） |
| `entropy_quantity` | [エントロピー相当量](#^entropy-quantity) |
| `evaluation_archive` | [保管記録](#^evaluation-archive) |
| `evaluation_declaration` | [評価宣言](#^evaluation-declaration) |
| `evaluation_gauge` | [計器](#^evaluation-gauge) |
| `evaluation_output` | [評価出力](#^evaluation-output) |
| `event_allocation_rule` | [分解規則](#^event-allocation-rule) |
| `event_history` | [経路履歴](#^event-history) |
| `external_constraint` | [制約](#^external-constraint) |
| `initial_tau` | [宣言厚み](#^declared-thickness) |
| `instantaneous_classification` | [瞬間分類](#^instantaneous-classification) |
| `irreversible_latched` | [不可逆ラッチ](#^irreversible-latch) |
| `NOT_OBSERVABLE` | [観測不能](#^not-observable) |
| `observation_event` | [観測事象](#^observation-event) |
| `observation_projection_rule` | [射影規則](#^observation-projection-rule) |
| `observation_value` | [観測値](#^observation-value) |
| `omega` | [構造連続性](#^structural-continuity) |
| `other_target_index` | [他構造](#^other-target) |
| `OUT_OF_DESCRIPTION_DOMAIN` | [定義域外](#^out-of-domain) |
| `R`・`R_upper`・`R_lower`・`R_dir` | [境界接近比](#^boundary-approach-ratio)、側別比 |
| `r_warn`・`r_handoff`・`r_irrev`（出力 `thresholds.R_warn` など） | 閾値 |
| `R_op`・`Rop`・`rop`・`r_op` | 互換入力（→ `R_handoff`・`r_handoff`）。新しい文書では使わない |
| `remaining_absorption_margin`（旧 `remaining_slack`） | [残存吸収余白](#^remaining-absorption-margin) |
| `remaining_ratio_margin` | [残存比率余白](#^remaining-ratio-margin) |
| `residual_deviation` | [残留ズレ](#^residual-deviation) |
| `reversible_deviation` | [可逆成分](#^reversible-deviation) |
| `subject_target` | [自構造](#^subject-target) |
| `target_physical_state` | [対象状態](#^target-physical-state) |
| `target_state` | [状態区分](#^target-state) |
| `tau`・`observed_tau` | [吸収厚み](#^absorption-thickness) |
| `tau_upper`・`tau_lower` | [側別有効ゲート幅](#^side-specific-gate-width) |
| `temporary_reversible_deviation` | [一時的な可逆成分](#^temporary-reversible-deviation) |
| `thickness_composition_rule` | [合成規則](#^thickness-composition-rule) |
| `transition_phase` | [遷移位相](#^transition-phase) |
| `work_quantity` | [仕事量](#^work-quantity) |

---

## 4. 添字とラベルの約束

### 4.1 添字・上付き

| 表示 | 意味 |
|---|---|
| $_n$ | 構造更新番号。事象 $\mathrm{Ev}_n$ が状態を $n-1$ から $n$ へ進める（時刻ではない） |
| $_t$ | 時刻（FORMULA・AXIOMS） |
| $_0$ | 評価開始時・遷移前 |
| $^{[e]}$ | 構造要素 $e$ |
| $^{(\mathrm{self})}$ 、 $^{(i)}$ | 自構造、他構造 $i$ |
| $^{(j)}$ | 評価番号 $j$ |
| $^{(-)}$ 、 $^{(+)}$ | 一つの事象の前と後 |
| $_{\mathrm{upper}}$ 、 $_{\mathrm{lower}}$ | 上側、下側（二次式） |
| $_{\mathrm{warn}}$ 、 $_{\mathrm{handoff}}$ 、 $_{\mathrm{irrev}}$ | 閾値の種類 |
| $^{\mathrm{temp}}$ | 一時的 |
| $_{\mathrm{low}}$ 、 $_{\mathrm{high}}$ | 比べる二つの対象（導出文書 命題4） |

### 4.2 ラベル（規則の対象外）

| ラベル | 意味 | 注意 |
|---|---|---|
| P0〜P9 | 導出文書の前提 | — |
| (i)〜(vi) | P9と第3部の条件（ローマ数字） | 他構造の添字 $i$ とは別 |
| 【1】〜【11】 | 導出文書 第1部の節 | — |
| 段1〜段7 | 導出の鎖の段 | — |
| 補題1〜3、命題0〜6（2a・2bを含む） | 導出文書の補題・命題 | — |
| LC-1〜LC-4 | 連結条件 | 以前のC1〜C4 |
| §n | 文書の節 | — |
| 逆導出A・B | 逆導出の区分 | — |
| 大文字の英語（PERMITなど） | 正規状態・分類の名前 | — |
| 表の中の「A」「B」 | 比べる対象の名前 | 記号ではない |

---

## 5. 混同の記録（日付順）

中身は各見出しの「混同注意」にある。ここは日付順の案内である。

| 日付 | 何と何を混同したか | 見出し |
|---|---|---|
| 2026-09-26 | 吸収厚み（総幅）と、残り（余白） | [吸収厚み](#^absorption-thickness)、[残存吸収余白](#^remaining-absorption-margin) |
| 2026-09-27 | 「逆導出」の語が少なくとも九つの意味で使われていた | [逆導出](#^reverse-derivation) |
| 2026-09-27 | 方向性だけの指示を、正典の書き込みの許可と取り違えた（作業の進め方） | 経過の記録 4章 |
| 2026-09-28 | 蓄積ズレが減り得るか（可逆成分を含むか）が正典になかった | [蓄積ズレ](#^accumulated-deviation) |
| 2026-09-28 | 「可逆進入」と正典の「可逆成分」 | [可逆成分](#^reversible-deviation) |
| 2026-09-28 | 基準状態 $x_{\mathrm{ref}}$ と参照状態 $x_{\mathrm{exact}}$ | [基準状態](#^reference-state) |
| 2026-09-28 | 観測不能とCONFESSION（両方向の誤り） | [観測不能](#^not-observable) |
| 2026-09-28 | Π⁻¹（逆推論）と Π⁻¹（逆導出） | [逆推論](#^reverse-inference) |
| 2026-09-29 | 補充・補修・復元と、構造要素の付加 | [構造要素の付加](#^structural-element-addition)、[補充](#^replenishment)、[補修](#^repair) |
| 2026-09-29 | 測定し直し・構造の変化と、次の評価スナップショット | [評価スナップショット](#^evaluation-snapshot) |
| 2026-09-29 | 矯正と補修（残留ズレは減るか） | [矯正](#^straightening) |
| 2026-09-29 | 健全な要素を外すことと、破断 | [構造要素の除去](#^structural-element-removal) |
| 2026-09-29 | 一時的に狭まる幅と、実効厚みの減少 | [一時的な可逆成分](#^temporary-reversible-deviation) |
| 2026-09-29 | $\tau_{\mathrm{restored}}$ と、付加を含む全体の厚み | [復元後の吸収厚み](#^restored-thickness) |
| 2026-09-29 | 他構造の評価出力と、観測された物理的事象 | [境界接近比](#^boundary-approach-ratio)、[他構造](#^other-target) |
| 2026-09-29 | 保存された評価出力 $R$ と、物理法則の中の比 | [逆導出](#^reverse-derivation) |
| 2026-09-29 | 物理状態・評価状態・経路履歴 | [対象状態](#^target-physical-state)、[経路履歴](#^event-history) |
| 2026-09-29 | 単一要素の $\tau_0$ ・ $\lambda_n$ と、要素を複数にした一般形 | [劣化度](#^degradation-fraction)、[宣言厚み](#^declared-thickness) |
| 2026-09-29 | 字体・大小だけの区別（ $\mathcal{D}$ と $D$ 、 $\Gamma$ と $\gamma$ 、 $\Lambda$ と $\lambda$ 、 $Q$ と $q$ 、 $E$ と $e$ など） | 各見出し、0.5 |
| 2026-09-29 | 正典に加えた記号（制約 $C$ ・仕事量 $W$ ）と、導出文書の $\mathcal{C}_n$ ・ $\mathcal{W}_n$ （装飾だけの区別）。 $\mathcal{K}$ とknee値 $k$ | [構成](#^active-elements)、[対象状態](#^target-physical-state)、[計器](#^evaluation-gauge) |
| 2026-09-29 | 評価出力の使い道を狭く書いた | [評価出力](#^evaluation-output) |
| 2026-09-29 | 差分 $\Delta$ の向き（前進と後退） | 2.4 |
| 2026-09-29 | 記録の個数と絶対値（ $\lvert\cdot\rvert$ ） | [経路履歴](#^event-history) |
| 2026-09-29 | 正典v2.4の補助構造量（ $\omega$ ・ $\mathrm{Phase}$ ・ $C$ ・ $W$ ・ $\mathrm{entropy}$ ）が辞書になかった。 $\omega$ を「遷移継続量」とも呼んでいた（docs 12章） | [構造連続性](#^structural-continuity)、[遷移位相](#^transition-phase)、[制約](#^external-constraint)、[仕事量](#^work-quantity)、[エントロピー相当量](#^entropy-quantity) |
| 2026-09-30 | 余裕と余白（総幅 $\tau$ と残り $M_\tau$ が同じ「余裕」になっていた） | [残存吸収余白](#^remaining-absorption-margin)、[残存比率余白](#^remaining-ratio-margin) |
| 2026-09-30 | 制約 $C$ （条件）と作用 $a_n$ （計上された入力） | [制約](#^external-constraint)、[作用](#^applied-action) |
| 2026-09-30 | 残差 $r$ と境界接近比 $R$ （大小だけの区別）。書体・大小だけで区別しない規則をFORMULA §7の規範にした | 0.5、2.2 |
| 2026-10-22 | 不可逆の前の兆候を「可視化」「見える」とだけ書いたことと、観測できる物理的事象（見える・聞こえる・触れて分かる・計器に出る） | [対象状態](#^target-physical-state)、[経路履歴](#^event-history) |
| 2026-10-22 | 正典の二重ゆらぎと、論文系列の手法名「二重揺らぎ名目計算」 | [二重ゆらぎ](#^double-fluctuation) |
| 2026-10-23 | 二重ゆらぎを、 $R$ の増加傾向より早い警報と期待したこと | [二重ゆらぎ](#^double-fluctuation) |
| 2026-11-08 | 許容範囲と、吸収厚み $\tau$ （意味的な許容幅ではない）。英語の tolerance は耐障害性や値一つの許容差と読まれやすい | [許容範囲](#^allowable-range)、[吸収厚み](#^absorption-thickness) |
| 2026-11-12 | 事実・事象・現象・現実を区別せず使っていた（「事実・事象」の一括、「現実の〜」48回の大半が実在の意味） | [事実](#^fact)、[事象](#^event)、[現象](#^phenomenon)、[現実](#^situation-at-hand) |
| 2026-11-12 | 実在と存在の範囲、実在の英訳に actuality を当てかけたこと | [実在](#^reality)、[存在](#^existence) |
| 2026-11-12 | 平均値などの数値（実在以外の存在）を、実在の事象として扱う誤り | [事象](#^event)、[実在](#^reality) |
| 2026-11-13 | 現象を事象の下位に置いたこと、事象を実在の中の発生に限ったこと。「存在するが実在しない」という言い方（日常の日本語では矛盾に読める） | [事象](#^event)、[現象](#^phenomenon)、[実在](#^reality)、[存在](#^existence) |
| 2026-11-16 | 作用進入項と、旧名「可逆進入」・作用 $a_n$ そのもの。残留進入項の「残留」と残差 $\xi$ 。閾値余白と残存吸収余白（ $\theta=1$ のときだけ一致）。構成変化項の「構成」と合成規則 | [作用進入項](#^action-penetration-term)、[残留進入項](#^residual-penetration-term)、[閾値余白](#^threshold-margin)、[構成変化項](#^composition-term) |
| 2026-11-18 | 「出口」の語が終端を1つに見せることと、分岐ごとの残し場所 | [分岐口](#^branch-point) |
| 2026-11-18 | 宣言（規則）が対象に合っていないことと、データの誤り・不明 | [宣言不適合](#^declaration-misfit)、[告白](#^confession) |
| 2026-11-18 | 台帳記録欄と判定用十分状態 | [台帳記録欄](#^ledger-record-fields)、[判定用十分状態](#^decision-sufficient-state) |
| 2026-11-20 | 二次残差ゲートと同じ形の関数を、残差 $\xi$ （参照状態との差・計算の精度補完）と遅延参照残差（自分の過去位置との差・実機の減衰）の両方に使っていたこと。関数の形は同じでも、入力の意味と用途が違う | [残差](#^residual) |

---

**Copyright (c) 2026 M-Tokuni — Nomological Ring Axioms / Intensional Dynamics Engine**
