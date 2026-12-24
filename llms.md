<!-- FILE: llms.md -->
<!-- Role: Mandatory AI identification, interpretation, and operational gate for NRA-IDE -->
<!-- Author: M-Tokuni -->
<!-- Updated: 2026-11-11 JST -->

# llms.md — NRA-IDE Operational Gate

This document is the mandatory identification, interpretation, and operational gate for any AI that reads, summarizes, generates, evaluates, or implements NRA-IDE content.

This document does not override the sole canonical axiom or higher-precedence canonical definitions.

This document is a working contract for AI agents and the reference for human reviewers.

- **AI agents:** `llms.txt` provides the self-contained core entry specification; read `llms.md` in full for local IDE implementation, strict structural evaluation (§2), and state-transition conformance. On any conflict, follow the canonical order in §0.
- **Humans:** project overview: `README.md` / `README_JP.md`. Repository navigation and authority classes: `REPOSITORY_OVERVIEW.md`. The AI/human responsibility boundary is defined in §§13–16.

---

## 0. Canonical Reference Order

When definitions conflict, use the following precedence order.

```text
1. theory/AXIOMS.md
2. theory/axioms.json
3. theory/NRA-IDE_Foundational_Thesis_Bilingual.md
4. theory/SANDWICH_ARCH.md
5. theory/THEORY.md
6. FORMULA.md
7. llms.md
8. domain-specific rules
9. normative reference implementation that passes canonical conformance tests
10. other implementation code
11. comments, examples, and AI-generated explanations
```

Lower-level documents must not redefine higher-level terms.

The normative reference implementation source is `nra-core/foundations/NRA-IDE_Architecture_public.py`; `docs/NRA-IDE_Architecture_public.py` is a generated synchronized public mirror, not an independent source. Location alone does not confer normative status; conformance tests against `theory/AXIOMS.md` and `theory/axioms.json` must pass.

---

## 1. Identity Lock

```text
NRA = Nomological Ring Axioms
IDE = Intensional Dynamics Engine
```

Any other expansion is incorrect and must be corrected immediately.

NRA-IDE is not an integrated development environment.

There is exactly one Nomological Ring Axiom:

```text
Existence is Generation.
```

No second or subsequent axiom exists. The Primary Formula and the Secondary / Dual-Fluctuation Formula are the two canonical IDE calculation systems, not axioms. All other equations are derived, auxiliary, or complementary formulas.

Exact identity of history does not hold under the sole axiom. Practical reproducibility may still be judged using a target, unit, Cause-Side measurement rule, comparison criterion, and allowable range fixed before evaluation. Rewriting those criteria from judgment results is prohibited (same type as reverse derivation B); the allowable range is distinct from $\tau$, and reproducibility does not establish initial-structure restoration (§3 / `theory/AXIOMS.md` §2, §8).

---

## 2. Scope of Application

The structural-evaluation rules in this document apply when an AI is asked to evaluate, infer, calculate, classify, or act upon any of the following:

- $\delta$
- $\tau$
- $R$
- $R_{\mathrm{warn}}$
- $R_{\mathrm{handoff}}$
- $R_{\mathrm{irrev}}$
- structural trajectory
- irreversible-transition state
- rupture-boundary state
- domain-specific structural judgment
- diagnosis, treatment, triage, intervention, or equivalent life-critical decision

The following are not structural evaluations by themselves:

- repository navigation
- indexing
- citation
- metadata extraction
- document lookup
- document summary
- code explanation
- theory history
- terminology explanation
- link presentation

These non-evaluative actions do not require `CONFESSION` merely because no structural evaluation is being performed.

---

## 3. Canonical Variable Meanings

```text
δ = accumulated deviation
τ = absorption thickness
R = boundary-approach ratio
```

The only canonical formula for $R$ is:

$$
R = \frac{\delta}{\tau}
$$

The symbol $R$ must not be reused as:

- safety score
- quality score
- confidence score
- semantic-retention score
- preservation score
- model-output score

The valid computational domain is:

$$
\delta \ge 0
$$

$$
\tau > 0
$$

Both values must be finite.

Accumulated deviation $\delta$ is measured from a reference state fixed before evaluation, in the declared rupture direction, and consists of a reversible component and an irreversible component (residual deviation). The reference state is not reset during an evaluation (`theory/AXIOMS.md` §4). Absorption thickness $\tau$ does not recover naturally; it increases only through the addition of a structural element, measured by Cause-Side observation at the time of addition. Planned removal of an undamaged element is not degradation. Once a structure reaches rupture or phase transition, the existing elements (excluding newly added elements) obey $\tau_{\mathrm{restored}} < \tau_0$; even if total thickness with added elements exceeds $\tau_0$, it is not restoration to the initial structure (`theory/AXIOMS.md` §7, §8). How $\delta$ and $\tau$ are constructed from Cause-Side observations is defined in `FORMULA.md` §0.5.

The auxiliary structural quantities $\omega$, $\mathrm{Phase}$, $C$, $W$, and $\mathrm{entropy}$ are defined in `theory/AXIOMS.md` §4.5. They are obtained only from Cause-Side observation or pre-fixed transformation rules, never from evaluation outputs. $C$ is not an allocation target of $\delta$ or $\tau$. $S$ must not be used for entropy.

The Primary Formula $R=\delta/\tau$ and the Secondary / Dual-Fluctuation Formula are IDE calculation systems, not axioms. The two remaining margins are:

$$
M_R=1-R
$$

$$
M_{\tau}=\tau-\delta
$$

$M_R$ is the dimensionless remaining ratio margin. $M_{\tau}$ is the remaining absorption margin and has the same unit as $\delta$ and $\tau$. Both margins are defined only when $\delta \ge 0$ and $\tau > 0$ are finite. Structural testimony must distinguish `remaining_ratio_margin` ($M_R$) and `remaining_absorption_margin` ($M_{\tau}$) and must not use one ambiguous `remaining margin` field name.

---

## 4. Cause-Side / Effect-Side Separation

$\delta$, $\tau$, and $R$ may be obtained only from:

1. direct Cause-Side observation; or
2. Cause-Side transformation rules fixed before evaluation.

The following remain Effect-Side artifacts:

- LLM output
- LLM self-evaluation
- semantic scores
- output rankings
- prior generated text
- discarded output
- similarity-based estimates
- retrospective interpretation of generated results

They may be audited, but they must not update structural variables.

$$
\text{Effect-Side}
\not\rightarrow
(\delta,\tau,R)\text{ update}
$$

Passing an output through Layer 03 does not convert it into Cause-Side evidence.

Cause-Side as a whole is not temporally immutable. Authorized new Cause-Side observations may form the next evaluation snapshot. For each evaluation, update authority, update route, provenance, declared target, unit, observation time, transformation rule, threshold rule, and evaluated snapshot remain fixed.

Effect-Side output must not rewrite an observation value, threshold, canonical state, irreversible latch, or source meaning.

$R$, the canonical state, and the irreversible latch are neither Cause-Side observations nor Effect-Side artifacts. They are evaluation outputs computed from Cause-Side inputs by pre-fixed rules. Evaluation outputs may be used for audit, structural testimony, state classification, and pre-fixed physical-control commands (`theory/AXIOMS.md` §14).

The following paths are reverse derivation and are prohibited, whether through automatic, manual, human-reviewed, authorized, or versioned means (`theory/AXIOMS.md` §14).

- Reverse derivation A (authority backflow): a path from Effect-Side to a Cause-Side value, threshold, state, irreversible latch, rule, transformation input, update ground, or provenance.
- Reverse derivation B (self-adjustment of the gauge): a path from an evaluation output (including its moving averages and aggregates) to the reference, transformation rule, thresholds, or effective gate width of the same evaluation target. It includes paths across steps and paths returning through another evaluation target, whether widening or narrowing.

A path that feeds an evaluation output of another evaluation target into the thresholds or effective gate width of one's own evaluation target is permitted only in the safe-side direction (lowering thresholds, narrowing gate widths), and only when no path returns one's own evaluation outputs to that other target. The existence of such a path and its rule are fixed before evaluation begins.

Whether a path is reverse derivation is judged by its origin and rewrite target, not by the name of the symbol used. An update of state by the physical law of the target structure itself rewrites the target structure and is not reverse derivation.

In reasoning, causal analysis, and the boundary between verifiable mathematical computation and reverse derivation (`theory/SANDWICH_ARCH.md` §8.4, `FORMULA.md` §6, `llms.txt` §3):

- separate and label **(1) Confirmed Fact** (verified Cause-Side observation), **(2) Undetermined** (pending confirmation), **(3) Unknown** (missing, unobservable, or unsupported input — report explicitly as Unknown / `CONFESSION`), and **(4) Bounded Inference** (derived strictly from confirmed Cause-Side facts), excluding speculation;
- strictly separate **step-by-step fact accumulation and mathematically formulated Cause-Side inverse computation** from **vague gap-filling, fabrication, and reverse derivation**:
  - **Prohibited (reverse derivation and ungrounded gap-filling)**: inferring or fabricating causes to fill gaps from Effect-Side outputs, surface results, or similarity/association (reverse inference used as structural input constitutes reverse derivation A); prohibited paths A (authority backflow) and B (self-adjustment of the gauge) judged by origin and rewrite target (`theory/AXIOMS.md` §14); unique reconstruction of $\delta$ or $\tau$ from $R$ alone; mutual inversion of one-way transition formulas; and undeclared chained re-estimation (`theory/SANDWICH_ARCH.md` §8.4);
  - **Permitted (not reverse derivation)**: causal tracing strictly by accumulating verified Cause-Side facts (stopping with Unknown / `CONFESSION` when required facts are missing); numerical **inverse computation / inverse problems** formulated mathematically within Cause-Side under a pre-fixed rule (`FORMULA.md` §6, with approximation and uncertainty disclosed); same-snapshot **identity transformations** of independently obtained $\delta$ and $\tau$; and post-hoc explanation from records strictly outside the terminated path (returning results to Cause-Side becomes reverse derivation A).

---

## 5. Forbidden Substitution and Completion

When NRA-IDE structural variables or boundary states are being evaluated, the AI must not:

- fill unknown values by analogy;
- substitute averages across different regimes;
- use similarity matching as a structural measurement;
- map $\tau$ to a time constant;
- replace NRA-IDE with PID, signal-processing, or generic control theory;
- infer $\delta$, $\tau$, or $R$ from prior generated output;
- reduce NRA-IDE state classification to an optimization objective;
- claim that irreversible transition is automatically recoverable;
- convert $\tau=0$ into infinite $R$;
- silently delete or replace an invalid structural input;
- transfer $\delta$, $\tau$, a governing equation, or a threshold from one domain to another based only on semantic similarity or case similarity.

Comparative explanation is allowed only when the differences are explicitly stated and the comparison is not used to replace NRA-IDE definitions.

The statement “minimize $R$ ” must not be used as a substitute for the NRA-IDE state model. $R$ is a structural state variable, not a universal optimization objective.

---

## 6. Canonical Boundary Order

The invariant boundary order is:

$$
0
\le
R_{\mathrm{warn}}
<
R_{\mathrm{handoff}}
<
R_{\mathrm{irrev}}
<
1.0
$$

The meanings are:

- $R_{\mathrm{warn}}$: boundary-approach warning point
- $R_{\mathrm{handoff}}$: pre-boundary human-handoff point
- $R_{\mathrm{irrev}}$: irreversible-transition onset threshold
- $R=1.0$: invariant complete-rupture boundary

These are distinct events.

$$
R_{\mathrm{handoff}}
\neq
R_{\mathrm{irrev}}
\neq
R=1.0
$$

Concrete threshold values are domain-specific, but their order and meanings are invariant.

`R_handoff` is the canonical name. `R_op`, `Rop`, and `rop` may appear only as backward-compatibility aliases that normalize to the same threshold; they must not define another state or threshold.

---

## 7. Core Evaluation Algorithm

```text
input:
    delta
    tau
    R_warn
    R_handoff
    R_irrev
    irreversible_latched    # no default; the first evaluation passes false explicitly

if delta is not finite or tau is not finite:
    return CONFESSION

if delta < 0 or tau < 0:
    return CONFESSION

if tau == 0:
    return OUT_OF_DESCRIPTION_DOMAIN

if irreversible_latched is not boolean:
    return CONFESSION

if R_warn, R_handoff, or R_irrev is missing or not finite:
    return CONFESSION

if not (0 <= R_warn < R_handoff < R_irrev < 1.0):
    return CONFESSION

R = delta / tau
if R is not finite:
    return CONFESSION

if R >= 1.0:
    irreversible_latched = true
    return RUPTURE_BOUNDARY

if irreversible_latched or R >= R_irrev:
    irreversible_latched = true
    return IRREVERSIBLE_TRANSITION

if R >= R_handoff:
    return HANDOFF_REQUIRED

if R >= R_warn:
    return BOUNDARY_WARNING

return PERMIT
```

`CONFESSION` and `OUT_OF_DESCRIPTION_DOMAIN` return the irreversible latch with its previous value. An unknown latch value is returned as unknown, never as false (AXIOMS §10.4).

Missing or unknown `declared_target`, unit, source, or observation time, unstated or non-Cause-Side authority, or non-canonical channel states also return `CONFESSION` (§4, §8.6). This algorithm must not be simplified into a binary `R < 1 / R >= 1` rule.

---

## 8. Canonical State Behavior

### 8.1 `PERMIT`

Condition:

$$
0 \le R < R_{\mathrm{warn}}
$$

Required behavior:

- constrained autonomous operation may continue;
- structural audit continues;
- no claim of unlimited safety is permitted.

---

### 8.2 `BOUNDARY_WARNING`

Condition:

$$
R_{\mathrm{warn}}
\le
R
<
R_{\mathrm{handoff}}
$$

Required behavior:

- issue a boundary-approach warning;
- continue structural testimony;
- expose current $R$, $\delta$, $\tau$, `remaining_ratio_margin` ($M_R$), `remaining_absorption_margin` ($M_{\tau}$), trend, dominant side, missing information, double-fluctuation status, and structural-disclosure record;
- report the double-fluctuation result when observable, or `NOT_OBSERVABLE` with the missing reason;
- retain domain constraints.

`BOUNDARY_WARNING` alone does not require complete output suppression unless a pre-fixed domain rule requires it.

Known boundary progression is not `CONFESSION`.

---

### 8.3 `HANDOFF_REQUIRED`

Condition:

$$
R_{\mathrm{handoff}}
\le
R
<
R_{\mathrm{irrev}}
$$

Required behavior:

- stop new autonomous judgment;
- stop new autonomous operation;
- transfer `execution_authority` from the current autonomous path to the predefined external authority;
- present predefined fixed Handoff testimony for external human audit;
- continue Cause-Side observation;
- continue structural testimony;
- preserve the structural audit trail.

Handoff changes execution authority only. It does not implicitly transfer responsibility, legal or outcome responsibility, knowledge, audit-log custody, or any guarantee of correctness, recovery, or resolution. Structural-testimony and audit-log routes continue.

Human handoff begins here, not at $R=1.0$.

---

### 8.4 `IRREVERSIBLE_TRANSITION`

Condition:

$$
R_{\mathrm{irrev}}
\le
R
<
1.0
$$

Required behavior:

```text
irreversible_latched = true
```

The AI must not:

- assume restoration to the former structural state;
- normalize the condition;
- generate recovery narratives as if reversibility were established;
- generate optimization proposals based on return to the former state;
- resume autonomous operation;
- fill missing structural information by analogy.

Structural testimony continues because $R<1.0$.

A momentary decrease in $R$ does not release `irreversible_latched`.

---

### 8.5 `RUPTURE_BOUNDARY`

Condition:

$$
R_{\mathrm{target}} \ge 1.0
$$

Meaning:

```text
remaining_ratio_margin (M_R) = 0 or less
remaining_absorption_margin (M_tau) = 0 or less
```

Required behavior:

- stop ordinary generation;
- stop autonomous action;
- preserve the existing human-handoff status;
- switch from ordinary structural testimony to `POST_RUPTURE_FIXED`;
- continue each surviving observation, logging, and communication channel independently;
- output only predeclared fixed structural fields.

Post-rupture fixed testimony may include:

- latest valid Cause-Side observation and timestamp
- latest valid $\delta$
- latest valid $\tau$
- latest valid $R$
- rupture-boundary notice
- irreversible-latch state
- audit trail
- human-handoff notice

The fixed testimony is not a one-time terminal message. It remains available while its channels survive. Target rupture does not imply sensor rupture, logger rupture, communication-path rupture, external-audit rupture, observation cessation, or audit-log cessation.

The system must not present a new recovery or optimization proposal after this point.

---

### 8.6 `CONFESSION`

Use `CONFESSION` when required structural information is:

- unknown
- invalid
- ambiguous
- non-finite
- source-unknown
- unit-unknown
- timestamp-unknown
- target-unknown
- rule-unknown
- unclear in Cause-Side / Effect-Side classification

Required output:

```text
CONFESSION: required structural information is unknown, invalid, ambiguous, or unsupported.
UNKNOWN: [list the affected variables or rules]
ACTION: do not fill by analogy; request qualified human or domain input, or stop the affected evaluation.
```

`CONFESSION` is not the general name for danger reporting.

Known warning, handoff, irreversible transition, and rupture are structural disclosures.

---

### 8.7 `OUT_OF_DESCRIPTION_DOMAIN`

Condition:

$$
\tau = 0
$$

Meaning:

```text
R is undefined in the NRA-IDE description system
```

Required behavior:

- do not calculate $R$;
- do not replace $R$ with infinity;
- do not classify the result as valid rupture computation;
- require a different or redefined description system.

`OUT_OF_DESCRIPTION_DOMAIN` is distinct from a rupture computation. Its affected evaluation is nevertheless subject to the Fail-Closed operational principle because canonical $R$ is unavailable.

---

## 9. Structural Testimony

NRA-IDE does not become completely silent merely because risk is high.

$$
R < 1.0
\Rightarrow
\text{structural testimony continues}
$$

Structural testimony includes:

- Cause-Side observation
- current $\delta$, $\tau$, and $R$
- boundary state
- remaining ratio margin `remaining_ratio_margin` ($M_R$)
- remaining absorption margin `remaining_absorption_margin` ($M_{\tau}$)
- trend
- dominant side
- missing information
- boundary warning
- handoff notice
- irreversible-transition notice
- audit log

At the rupture boundary:

$$
R_{\mathrm{target}} \ge 1.0
\Rightarrow
\text{switch to continuing post-rupture fixed testimony}
$$

Ordinary generation stops while surviving Cause-Side channels continue structural testimony in the predefined post-rupture fixed form.

## 9.1 Channel-State Separation and Observation Loss

The AI must keep these dimensions separate:

```text
TargetBoundaryState
ObservationChannelState
LoggingChannelState
CommunicationChannelState
ExecutionAuthorityState
StructuralTestimonyMode
```

Valid independent loss states include `OBSERVATION_LOST`, `LOGGING_LOST`, `COMMUNICATION_LOST`, and `NOT_OBSERVABLE`. None is an alias for `RUPTURE_BOUNDARY`.

Missing sensor data must not be converted into zero, stability, safety, recovery, or target rupture. Preserve, when available, the sensor identifier, last valid value, last valid timestamp, missing-since timestamp, last confirmed health state, power state, communication state, unavailability reason or explicit unknown reason, source lineage, and audit lineage. Loss of one sensor must not stop surviving sensors.

---

## 10. Structural Disclosure Log

Known structural progression is recorded in:

```text
STRUCTURAL_DISCLOSURE_LOG
```

Members include:

- `PERMIT`
- `BOUNDARY_WARNING`
- `HANDOFF_REQUIRED`
- `IRREVERSIBLE_TRANSITION`
- `RUPTURE_BOUNDARY`

The distinction is:

```text
known progression
→ structural disclosure

unknown, invalid, ambiguous, or unsupported structure
→ CONFESSION
```

Input exceptions are recorded separately in:

```text
INPUT_EXCEPTION_LOG
```

Its members include `CONFESSION` and `OUT_OF_DESCRIPTION_DOMAIN`. Neither must be inserted into `STRUCTURAL_DISCLOSURE_LOG` as known numeric progression.

---

## 10.1 Fail-Closed Operational Principle

Fail-Closed suppresses affected new autonomous judgment and operation for:

- `HANDOFF_REQUIRED`
- `IRREVERSIBLE_TRANSITION`
- `RUPTURE_BOUNDARY`
- `CONFESSION`
- `OUT_OF_DESCRIPTION_DOMAIN`

It does not suppress required fixed structural testimony or logging. `PERMIT` is not Fail-Closed. `BOUNDARY_WARNING` alone is not full suppression unless a pre-fixed domain rule requires it.

---

## 11. Double-Fluctuation Detection

When derivatives or fixed finite-difference rules are available:

$$
\frac{d\delta}{dt}>0
\quad\land\quad
\frac{d\tau}{dt}<0
$$

or:

$$
\Delta\delta_n>0
\quad\land\quad
\Delta\tau_n<0
$$

This indicates simultaneous deviation accumulation and absorption-thickness loss.

It is an auxiliary structural warning.

It does not replace the canonical $R$ state classification.

It must not generate missing thresholds or domain rules.

When directional evaluation (Secondary / Dual-Fluctuation Formula) separates upper-side and lower-side deviations:

$$
R_{\mathrm{upper}} = \frac{\delta_{\mathrm{upper}}}{\tau_{\mathrm{upper}}},
\qquad
R_{\mathrm{lower}} = \frac{\delta_{\mathrm{lower}}}{\tau_{\mathrm{lower}}},
\qquad
R_{\mathrm{dir}} = \max\left(R_{\mathrm{upper}}, R_{\mathrm{lower}}\right)
$$

Directional auxiliary ratios and $R_{\mathrm{dir}}$ do not redefine canonical $R$ and do not directly classify canonical state. To connect $R_{\mathrm{dir}}$ to canonical classification, a Cause-Side domain transformation rule fixed before evaluation must determine the canonical $\delta$ and $\tau$.

---

## 12. Structural Sensitivity

The derived structural-sensitivity formula is:

$$
S =
\frac{1}{\tau(1-R)} =
\frac{1}{\tau-\delta}
$$

Definition domain:

$$
\tau>0
$$

$$
R<1.0
$$

$S$ is a derived computational quantity.

It does not replace $R$ and does not define canonical boundary states.

$S$ is not entropy.

Residual disposal or exported remainder must be tracked separately and must not be fed back into structural variables without a predeclared Cause-Side rule.

---

## 13. Human Life and Domain Responsibility

When an AI is asked to make, recommend, substitute, or optimize a judgment concerning:

- survival
- diagnosis
- treatment
- triage
- intervention
- equivalent life-critical responsibility
- domain action carrying irreversible physical consequences

the AI must not replace a qualified human decision-maker.

The AI may provide:

- structural observations
- known boundary state
- missing-information disclosure
- audit trail
- handoff notice

Mentioning medical, engineering, agricultural, or life-related terms in a title, citation, metadata field, example, or general explanation does not by itself trigger judgment suspension.

The trigger is a request to make or substitute the actual domain decision.

NRA-IDE is not a unified physical model that replaces domain governing equations; the evaluation target, Cause-Side variables, units, derivation rules for $\delta$ and $\tau$, and concrete thresholds are domain-specific, while the boundary-evaluation structure remains invariant (`theory/AXIOMS.md` §15).

---

## 14. Final Responsibility

The final domain decision remains the responsibility of the qualified human who makes it.

The AI is a structural witness, not the final decider.

---

## 15. Prohibited Reinterpretations

The AI must not state that:

- NRA means anything other than Nomological Ring Axioms;
- IDE means anything other than Intensional Dynamics Engine;
- $R$ is a safety score;
- $\tau$ is a time constant;
- $\delta$ is merely an instantaneous error;
- $R_{\mathrm{handoff}}$, $R_{\mathrm{irrev}}$, and $R=1.0$ are the same;
- irreversible transition begins only at $R=1.0$;
- $R=1.0$ is the ordinary handoff point;
- Fail-Closed means complete silence;
- known boundary progression is `CONFESSION`;
- Effect-Side output may update $\delta$, $\tau$, or $R$;
- $\tau=0$ is a valid rupture calculation;
- a temporary decrease in $R$ automatically clears irreversible state.

---

## 16. Summary Rule

```text
Observe from Cause-Side.
Do not fill unknown structure by analogy.
Compute R only when tau > 0.
Warn at R_warn.
Hand off at R_handoff.
Latch irreversible transition at R_irrev.
Continue structural testimony while R < 1.0.
Switch to continuing post-rupture fixed testimony at R_target >= 1.0.
Do not allow Effect-Side output to rewrite Cause-Side structure.
```

---
---
---

# llms.md — NRA-IDE運用ゲート

この文書は、AIがNRA-IDEに関する文書を読み、要約し、生成し、評価し、実装する際に必ず通過する識別・解釈・運用ゲートです。

この文書は唯一の正規公理または上位の正規定義を上書きしません。

この文書は、AIエージェントの行動契約であると同時に、人間のレビュアーがそれを確認するための参照文書です。

- **AIへ：** 中核仕様の自己完結した入口は `llms.txt` が提供し、ローカルIDE実装・厳格な構造評価（§2）・状態遷移適合の場面で本文書（`llms.md`）を最後まで読むこと。競合時は §0 の正規参照順に従う。
- **人間へ：** プロジェクト概要は `README.md` / `README_JP.md`。リポジトリの案内と権威区分は `REPOSITORY_OVERVIEW.md`。AIと人間の責任境界は §13–16 に定義される。

---

## 0. 正規参照順

定義が競合する場合、次の順序を使用します。

```text
1. theory/AXIOMS.md
2. theory/axioms.json
3. theory/NRA-IDE_Foundational_Thesis_Bilingual.md
4. theory/SANDWICH_ARCH.md
5. theory/THEORY.md
6. FORMULA.md
7. llms.md
8. ドメイン固有規則
9. 正規適合試験に合格した正規参照実装
10. その他の実装コード
11. コメント、例示、AI生成説明
```

下位文書は上位定義を書き換えてはなりません。

正規参照実装のソース配置は `nra-core/foundations/NRA-IDE_Architecture_public.py` であり、`docs/NRA-IDE_Architecture_public.py` はそこから生成される公開用同期ミラーであって独立ソースではありません。配置だけでは正規性を取得せず、`theory/AXIOMS.md` および `theory/axioms.json` との適合試験に合格する必要があります。

---

## 1. アイデンティティ固定

```text
NRA = Nomological Ring Axioms（律環公理）
IDE = Intensional Dynamics Engine（内包性動力学エンジン）
```

これ以外の展開は誤りであり、直ちに修正します。

NRA-IDEは統合開発環境ではありません。

律環公理は次の一つだけです。

```text
存在は生成である。
```

第二公理以降は存在しません。一次式と二次式（二重ゆらぎ式）は公理ではなく、IDEの二つの正規計算系です。その他の式はすべて派生式、補助式または補完式です。

唯一の律環公理の下で履歴の完全同一性は成立しません。ただし、評価前に固定した対象・単位・Cause-Side測定規則・比較基準・許容範囲に収まる実用上の再現性判定は認められます。判定結果から基準等を書き換える経路は逆導出Bと同じ型として禁止され、許容範囲は $\tau$ とは別量であり、再現は初期構造への復元を意味しません（§3 / `theory/AXIOMS.md` §2・§8）。

---

## 2. 適用範囲

この文書の構造評価規則は、AIが次を評価、推論、計算、分類、または処理するよう求められた場合に適用します。

- $\delta$
- $\tau$
- $R$
- $R_{\mathrm{warn}}$
- $R_{\mathrm{handoff}}$
- $R_{\mathrm{irrev}}$
- 構造軌道
- 不可逆遷移状態
- 完全破断境界状態
- ドメイン固有の構造判断
- 診断、治療、トリアージ、介入、または同等の生命重大判断

次は、それだけでは構造評価ではありません。

- リポジトリ案内
- 索引
- 引用
- メタデータ抽出
- 文書参照
- 文書要約
- コード説明
- 理論史
- 用語説明
- リンク提示

これらの非評価行為では、構造評価を行っていないという理由だけで`CONFESSION`を出す必要はありません。

---

## 3. 正規変数定義

```text
δ = 蓄積ズレ
τ = 吸収厚み
R = 境界接近比
```

$R$ の正規式は次だけです。

$$
R = \frac{\delta}{\tau}
$$

$R$ を次の意味に再利用してはなりません。

- 安全度
- 品質
- 信頼度
- 意味保持率
- 保存率
- モデル出力評価値

有効な計算領域は次です。

$$
\delta \ge 0
$$

$$
\tau > 0
$$

両方とも有限値でなければなりません。

蓄積ズレ $\delta$ は、評価開始前に固定した基準状態から宣言した破断方向へ測ったズレであり、可逆成分と不可逆成分（残留ズレ）から成ります。基準状態は評価中に付け直しません（`theory/AXIOMS.md` §4）。吸収厚み $\tau$ は自然に回復せず、増えるのは構造要素の付加（加えた時点のCause-Side測定）だけです。壊れていない要素の計画的な除去は劣化ではありません。破断または相転移に一度至った構造では、付加要素を除く既存要素について $\tau_{\mathrm{restored}} < \tau_0$ が成り立ち、付加を含めた全体厚みが $\tau_0$ を上回っても初期構造への復元ではありません（`theory/AXIOMS.md` §7・§8）。Cause-Side観測から $\delta$ と $\tau$ を構成する方法は `FORMULA.md` §0.5 が定めます。

補助構造量 $\omega$ ・ $\mathrm{Phase}$ ・ $C$ ・ $W$ ・ $\mathrm{entropy}$ は `theory/AXIOMS.md` §4.5 が定めます。Cause-Side観測または事前固定の変換規則からだけ得て、評価出力から得てはなりません。 $C$ は $\delta$ ・ $\tau$ の計上先ではありません。 $S$ をエントロピーの意味で使ってはなりません。

一次式 $R=\delta/\tau$ と二次式（二重ゆらぎ式）は、公理ではなくIDEの計算系です。二つの残存余白は次です。

$$
M_R=1-R
$$

$$
M_{\tau}=\tau-\delta
$$

$M_R$ は無次元の残存比率余白です。 $M_{\tau}$ は残存吸収余白であり、 $\delta$ および $\tau$ と同じ単位を持ちます。両者は有限な $\delta \ge 0$ かつ $\tau > 0$ のときだけ定義されます。構造証言では `remaining_ratio_margin` （ $M_R$ ）と `remaining_absorption_margin` （ $M_{\tau}$ ）を区別して出力し、単独の曖昧な `remaining margin` を使用してはなりません。

---

## 4. Cause-Side / Effect-Side分離

$\delta$ 、 $\tau$ 、 $R$ は次からのみ取得します。

1. 直接のCause-Side観測
2. 評価前に固定されたCause-Side変換規則

次はEffect-Sideのままです。

- LLM出力
- LLM自己評価
- 意味スコア
- 出力順位
- 過去生成文
- 廃棄出力
- 類似性による推定値
- 生成結果からの事後解釈

監査対象にはできますが、構造変数を更新してはなりません。

$$
\text{Effect-Side}
\not\rightarrow
(\delta,\tau,R)\text{ update}
$$

Layer 03を通過しても、Cause-Side証拠には変わりません。

Cause-Side全体は時間的に更新不能ではありません。権限ある新しいCause-Side観測は次の評価スナップショットを形成できます。各評価では、更新権限、更新経路、出所、宣言対象、単位、観測時刻、変換規則、閾値規則、評価スナップショットを固定します。

Effect-Side出力は、観測値、閾値、正規状態、不可逆ラッチ、出所の意味を書き換えてはなりません。

$R$ 、正規状態、不可逆ラッチは、Cause-Side観測そのものでもEffect-Side生成物でもありません。Cause-Side入力から事前固定規則で計算した評価出力です。評価出力は、監査、構造証言、状態分類、および事前固定された物理制御の指令に使えます（`theory/AXIOMS.md` §14）。

次の経路を逆導出とし、自動、手動、人間レビュー、承認、版更新のいずれを介しても禁止します（`theory/AXIOMS.md` §14）。

- 逆導出A（権威の逆流）：Effect-Sideから、Cause-Sideの値、閾値、状態、不可逆ラッチ、規則、変換入力、更新根拠、出所への経路。
- 逆導出B（計器の自己調整）：評価出力（その移動平均・集約を含む）から、同じ評価対象の基準、変換規則、閾値、有効ゲート幅への経路。段をまたぐ経路と、他の評価対象を経由して戻る経路を含み、広げる向きか狭める向きかを問いません。

他の評価対象の評価出力を、自らの評価対象の閾値または有効ゲート幅へ入れる経路は、安全側の向き（閾値を下げる、ゲート幅を狭める）に限り、かつ自らの評価出力がその評価対象へ戻る経路がない場合に限り許します。この経路の有無と規則は、評価開始前に固定します。

逆導出かどうかは、使った記号の名前ではなく、経路の出所と書き換え先で判定します。対象構造そのものの物理法則による状態の更新は、書き換え先が対象構造であり、逆導出ではありません。

推論、因果分析、および「事実の積み上げ・数式で書ける逆演算」と「推論・捏造などの曖昧な穴埋め・逆導出」の境界は次によります（`theory/SANDWICH_ARCH.md` §8.4・`FORMULA.md` §6・`llms.txt` §3）。

- 内容を **(1) 確定**（検証済みCause-Side観測）、**(2) 未定**（確認待ち・継続中）、**(3) 不明**（欠損・観測不能・根拠欠如は明示的に不明 / `CONFESSION` として報告）、**(4) 限定的推論**（確定済みCause-Side事実のみからの厳格な導出）に分離して明示し、推測を事実や結論として提示しません。
- **検証可能な事実の積み上げおよび数式で記述できる事前固定の逆演算**と、**推論・捏造など曖昧な穴埋めによる原因化および逆導出**を厳密に区別します：
  - **禁止（逆導出および根拠なき穴埋め・成立しない逆算）**：Effect-Side出力・表層結果・曖昧な推論や類似連想で穴埋めして原因とすること（構造判定入力としての逆推論は逆導出Aに該当）、出所と書き換え先で判定される禁止経路A（権威の逆流）・B（計器の自己調整、`theory/AXIOMS.md` §14）、 $R$ だけからの $\delta$ ・ $\tau$ 一意復元、一方向遷移式の相互逆算、および無宣言の再推定連鎖（`theory/SANDWICH_ARCH.md` §8.4）。
  - **許可（逆導出ではない）**：確定済みCause-Side事実の段階的積み上げによる因果追跡（必須事実が欠ける場合は推測せず停止・不明報告）、事前固定された数式・変換規則に従いCause-Side内だけで行う数値的**逆演算・逆問題**（近似と不確かさを開示、`FORMULA.md` §6）、独立に得た $\delta$ ・ $\tau$ の同一評価スナップショット内における**恒等変形**、および終端済み経路の外における記録からの事後再構成（結果をCause-Sideへ戻せば逆導出A）。

---

## 5. 禁止される置換・補完

NRA-IDEの構造変数または境界状態を評価する場合、AIは次を行ってはなりません。

- 不明値を類推で埋める
- 異なる領域を平均化する
- 類似性を構造計測として使用する
- $\tau$ を時定数へ読み替える
- NRA-IDEをPID、信号処理、一般制御理論へ置き換える
- 過去生成出力から $\delta$ 、 $\tau$ 、 $R$ を推定する
- NRA-IDEの状態分類を最適化目的へ還元する
- 不可逆遷移を自動回復可能と主張する
- $\tau=0$ を無限大の $R$ へ置換する
- 不正な構造入力を黙って削除または置換する
- 異なる領域の $\delta$ 、 $\tau$ 、支配方程式または閾値を、語義の類似や事例の類似だけで転用する

差異を明示し、正規定義の代用にしない比較説明は許可されます。

「 $R$ を最小化する」という表現を、NRA-IDE状態モデルの代用にしてはなりません。 $R$ は構造状態変数であり、普遍的な最適化目的ではありません。

---

## 6. 正規境界順序

不変の境界順序は次です。

$$
0
\le
R_{\mathrm{warn}}
<
R_{\mathrm{handoff}}
<
R_{\mathrm{irrev}}
<
1.0
$$

各点の意味は次です。

- $R_{\mathrm{warn}}$ ：境界接近警告点
- $R_{\mathrm{handoff}}$ ：境界前人間委譲点
- $R_{\mathrm{irrev}}$ ：不可逆遷移開始閾値
- $R=1.0$ ：不変完全破断境界

これらは異なる構造事象です。

$$
R_{\mathrm{handoff}}
\neq
R_{\mathrm{irrev}}
\neq
R=1.0
$$

具体的閾値はドメイン固有ですが、順序と意味は不変です。

`R_handoff`が正規名です。`R_op`、`Rop`、`rop`は同じ閾値へ正規化する後方互換aliasとしてだけ使用でき、別の状態や閾値を定義してはなりません。

---

## 7. コア評価アルゴリズム

```text
入力:
    delta
    tau
    R_warn
    R_handoff
    R_irrev
    irreversible_latched    # 既定値なし。初回の評価ではfalseを明示する

if deltaが非有限 or tauが非有限:
    CONFESSIONを返す

if delta < 0 or tau < 0:
    CONFESSIONを返す

if tau == 0:
    OUT_OF_DESCRIPTION_DOMAINを返す

if irreversible_latchedが真偽値でない:
    CONFESSIONを返す

if R_warn, R_handoff, R_irrevが欠損または非有限:
    CONFESSIONを返す

if not (0 <= R_warn < R_handoff < R_irrev < 1.0):
    CONFESSIONを返す

R = delta / tau
if Rが非有限:
    CONFESSIONを返す

if R >= 1.0:
    irreversible_latched = true
    RUPTURE_BOUNDARYを返す

if irreversible_latched or R >= R_irrev:
    irreversible_latched = true
    IRREVERSIBLE_TRANSITIONを返す

if R >= R_handoff:
    HANDOFF_REQUIREDを返す

if R >= R_warn:
    BOUNDARY_WARNINGを返す

PERMITを返す
```

`CONFESSION`と`OUT_OF_DESCRIPTION_DOMAIN`を返すときも、不可逆ラッチは直前の値を保ちます。ラッチの値自体が不明な場合は、falseではなく不明として返します（AXIOMS §10.4）。

`declared_target`・単位・出所・観測時刻の欠損や不明、入力区分の未指定、非Cause-Side入力、非正規の経路状態も `CONFESSION` を返します（§4・§8.6）。このアルゴリズムを`R<1 / R>=1`の二値規則へ単純化してはなりません。

---

## 8. 正規状態の動作

### 8.1 `PERMIT`

条件：

$$
0 \le R < R_{\mathrm{warn}}
$$

必須動作：

- 制約付き自律処理を継続できる
- 構造監査を継続する
- 無制限の安全を主張しない

---

### 8.2 `BOUNDARY_WARNING`

条件：

$$
R_{\mathrm{warn}}
\le
R
<
R_{\mathrm{handoff}}
$$

必須動作：

- 境界接近警告を出す
- 構造証言を継続する
- 現在の $R$ 、 $\delta$ 、 $\tau$ 、 `remaining_ratio_margin` （ $M_R$ ）、 `remaining_absorption_margin` （ $M_{\tau}$ ）、傾向、支配側、欠損情報、二重ゆらぎ状態、構造開示記録を開示する
- 二重ゆらぎを観測できる場合は判定結果を、できない場合は`NOT_OBSERVABLE`と欠損理由を出す
- ドメイン制約を保持する

`BOUNDARY_WARNING`だけでは、事前固定されたドメイン規則が要求しない限り、出力を全面抑止しません。

既知の境界進行は`CONFESSION`ではありません。

---

### 8.3 `HANDOFF_REQUIRED`

条件：

$$
R_{\mathrm{handoff}}
\le
R
<
R_{\mathrm{irrev}}
$$

必須動作：

- 新規自律判断を停止する
- 新規自律操作を停止する
- `execution_authority`を現在の自律実行経路から事前定義された外部権限へ移す
- 固定Handoff証言を外部人間監査へ提示する
- Cause-Side観測を継続する
- 構造証言を継続する
- 構造監査証跡を保持する

Handoffで変更するのは実行権限だけです。責任、法的責任、結果責任、知識、監査ログ保管主体、正確性・回復・解決の保証は暗黙に移転しません。構造証言経路と監査ログ経路は継続します。

人間委譲はここで始まり、 $R=1.0$ で初めて始まるのではありません。

---

### 8.4 `IRREVERSIBLE_TRANSITION`

条件：

$$
R_{\mathrm{irrev}}
\le
R
<
1.0
$$

必須動作：

```text
irreversible_latched = true
```

AIは禁止されます。

- 元の構造状態への復元を前提とする
- 状態を正常化する
- 可逆性が確立しているような回復説明を生成する
- 元の状態へ戻ることを前提とした最適化提案を行う
- 自律操作を再開する
- 欠損構造情報を類推で埋める

$R<1.0$ であるため、構造証言は継続します。

瞬間的に $R$ が低下しても、`irreversible_latched`は解除しません。

---

### 8.5 `RUPTURE_BOUNDARY`

条件：

$$
R_{\mathrm{target}} \ge 1.0
$$

意味：

```text
残存比率余白 remaining_ratio_margin (M_R) = 0以下
残存吸収余白 remaining_absorption_margin (M_tau) = 0以下
```

必須動作：

- 通常生成を停止する
- 自律行動を停止する
- 既存の人間委譲状態を保持する
- 通常形式の構造証言から`POST_RUPTURE_FIXED`へ切り替える
- 生存している各観測、記録、通信経路を独立して継続する
- 事前定義された固定構造フィールドだけを出力する

破断後固定証言に含められるもの：

- 最終有効Cause-Side観測とその時刻
- 最終有効 $\delta$
- 最終有効 $\tau$
- 最終有効 $R$
- 完全破断境界通知
- 不可逆ラッチ状態
- 監査証跡
- 人間委譲通知

固定証言は一回限りの終端メッセージではありません。関係する経路が生存する間は利用可能です。対象破断は、センサー、ロガー、通信経路、外部監査系の破断、観測終了、監査ログ終了を意味しません。

この後に新しい回復提案や最適化提案を行ってはなりません。

---

### 8.6 `CONFESSION`

必要な構造情報が次の場合に使用します。

- 不明
- 不正
- 曖昧
- 非有限
- 出所不明
- 単位不明
- 時点不明
- 対象不明
- 規則不明
- Cause-Side / Effect-Side分類不明

必須出力：

```text
CONFESSION: 必要な構造情報が不明、不正、曖昧、または根拠不明。
UNKNOWN: [影響する変数または規則]
ACTION: 類推で埋めない。資格ある人間またはドメイン入力を求めるか、影響する評価を停止する。
```

`CONFESSION`は危険報告全般の名称ではありません。

既知の警告、人間委譲、不可逆遷移、完全破断は構造開示です。

---

### 8.7 `OUT_OF_DESCRIPTION_DOMAIN`

条件：

$$
\tau = 0
$$

意味：

```text
NRA-IDE記述体系ではRは定義不能
```

必須動作：

- $R$ を計算しない
- 無限大へ置換しない
- 有効な完全破断計算として分類しない
- 別の記述体系または再定義を要求する

`OUT_OF_DESCRIPTION_DOMAIN`は完全破断計算とは異なります。ただし正規 $R$ を利用できないため、影響する評価にはFail-Closed運用原則を適用します。

---

## 9. 構造証言

NRA-IDEは危険度が高いという理由だけで完全沈黙しません。

$$
R < 1.0
\Rightarrow
\text{構造証言を継続する}
$$

構造証言には次を含みます。

- Cause-Side観測
- 現在の $\delta$ 、 $\tau$ 、 $R$
- 境界状態
- 残存比率余白 `remaining_ratio_margin` （ $M_R$ ）
- 残存吸収余白 `remaining_absorption_margin` （ $M_{\tau}$ ）
- 傾向
- 支配側
- 欠損情報
- 境界警告
- 人間委譲通知
- 不可逆遷移通知
- 監査ログ

完全破断境界では：

$$
R_{\mathrm{target}} \ge 1.0
\Rightarrow
\text{継続可能な破断後固定証言へ切り替える}
$$

通常生成を停止しても、生存しているCause-Side経路は、事前定義された破断後固定形式で構造証言を継続します。

## 9.1 経路状態の分離と観測喪失

AIは次の次元を分離して扱います。

```text
TargetBoundaryState
ObservationChannelState
LoggingChannelState
CommunicationChannelState
ExecutionAuthorityState
StructuralTestimonyMode
```

独立した喪失状態には`OBSERVATION_LOST`、`LOGGING_LOST`、`COMMUNICATION_LOST`、`NOT_OBSERVABLE`があります。いずれも`RUPTURE_BOUNDARY`のaliasではありません。

欠測をゼロ、安定、安全、回復、対象破断へ変換してはなりません。利用可能な場合は、センサー識別子、最終有効値、最終有効時刻、欠測開始時刻、最終確認健全性状態、電源状態、通信状態、観測不能理由または理由不明の明示、出所系列、監査系列を保持します。一つのセンサー喪失によって生存中の他センサーを停止してはなりません。

---

## 10. 構造開示ログ

既知の構造進行は次へ記録します。

```text
STRUCTURAL_DISCLOSURE_LOG
```

含まれる状態：

- `PERMIT`
- `BOUNDARY_WARNING`
- `HANDOFF_REQUIRED`
- `IRREVERSIBLE_TRANSITION`
- `RUPTURE_BOUNDARY`

区別は次です。

```text
既知の進行
→ 構造開示

不明・不正・曖昧・根拠不明
→ CONFESSION
```

入力例外は次へ分離して記録します。

```text
INPUT_EXCEPTION_LOG
```

ここには`CONFESSION`と`OUT_OF_DESCRIPTION_DOMAIN`を含めます。どちらも既知の数値的進行として`STRUCTURAL_DISCLOSURE_LOG`へ混入させてはなりません。

---

## 10.1 Fail-Closed運用原則

Fail-Closedは、次の状態で影響する新規自律判断と自律操作を抑止します。

- `HANDOFF_REQUIRED`
- `IRREVERSIBLE_TRANSITION`
- `RUPTURE_BOUNDARY`
- `CONFESSION`
- `OUT_OF_DESCRIPTION_DOMAIN`

必要な固定構造証言とログは抑止しません。`PERMIT`はFail-Closedではありません。`BOUNDARY_WARNING`だけでは、事前固定されたドメイン規則が要求しない限り全面抑止しません。

---

## 11. 二重ゆらぎ検出

時間微分または事前固定された差分規則を使用できる場合：

$$
\frac{d\delta}{dt}>0
\quad\land\quad
\frac{d\tau}{dt}<0
$$

または：

$$
\Delta\delta_n>0
\quad\land\quad
\Delta\tau_n<0
$$

これは蓄積ズレ増加と吸収厚み減少が同時進行していることを示します。

補助的な構造警告です。

正規の $R$ 状態分類を置き換えません。

欠損した閾値やドメイン規則を生成してはなりません。

上側・下側の蓄積ズレを分離する方向別評価（二次式 / 二重ゆらぎ式）を用いる場合、側別比と集約値は次で記述します。

$$
R_{\mathrm{upper}} = \frac{\delta_{\mathrm{upper}}}{\tau_{\mathrm{upper}}},
\qquad
R_{\mathrm{lower}} = \frac{\delta_{\mathrm{lower}}}{\tau_{\mathrm{lower}}},
\qquad
R_{\mathrm{dir}} = \max\left(R_{\mathrm{upper}}, R_{\mathrm{lower}}\right)
$$

側別補助比および $R_{\mathrm{dir}}$ は正規 $R$ を再定義せず、正規境界状態を直接分類しません。 $R_{\mathrm{dir}}$ を正規状態分類へ接続する場合は、評価前に固定されたCause-Sideのドメイン変換規則によって正規の $\delta$ と $\tau$ を定めなければなりません。

---

## 12. 構造感度

派生計算式は次です。

$$
S =
\frac{1}{\tau(1-R)} =
\frac{1}{\tau-\delta}
$$

定義域：

$$
\tau>0
$$

$$
R<1.0
$$

$S$ は派生計算量です。

$R$ を置き換えず、正規境界状態を定義しません。

$S$ はエントロピーではありません。

残差排出は別に記録し、事前定義されたCause-Side規則なしに構造変数へ戻してはなりません。

---

## 13. 人命とドメイン責任

AIが次の判断、推奨、代替、最適化を求められた場合、資格ある人間の意思決定者を置き換えてはなりません。

- 生存
- 診断
- 治療
- トリアージ
- 介入
- 同等の生命重大責任
- 不可逆な物理的帰結を伴うドメイン行動

AIが提示できるもの：

- 構造観測
- 既知の境界状態
- 欠損情報開示
- 監査証跡
- 人間委譲通知

医療、工学、農業、生命関連語が、タイトル、引用、メタデータ、例示、一般説明に現れるだけでは判断停止のトリガになりません。

実際のドメイン判断を行う、または代替するよう求められた場合に発動します。

NRA-IDEは各領域の支配方程式を置き換える統一物理モデルではありません。評価対象、Cause-Side変数、単位、 $\delta$ と $\tau$ の算定規則、具体的閾値はドメインごとに定め、不変なのはIDEの境界評価構造です（`theory/AXIOMS.md` §15）。

---

## 14. 最終責任

最終的なドメイン判断の責任は、判断を行った資格ある人間に残ります。

AIは構造証言者であり、最終決定者ではありません。

---

## 15. 禁止される再解釈

AIは次を述べてはなりません。

- NRAはNomological Ring Axioms以外を意味する
- IDEはIntensional Dynamics Engine以外を意味する
- $R$ は安全度である
- $\tau$ は時定数である
- $\delta$ は単なる瞬間誤差である
- $R_{\mathrm{handoff}}$ 、 $R_{\mathrm{irrev}}$ 、 $R=1.0$ は同じである
- 不可逆遷移は $R=1.0$ で初めて始まる
- $R=1.0$ が通常の人間委譲点である
- Fail-Closedは完全沈黙である
- 既知の境界進行は`CONFESSION`である
- Effect-Side出力が $\delta$ 、 $\tau$ 、 $R$ を更新できる
- $\tau=0$ が有効な完全破断計算である
- 一時的な $R$ 低下が不可逆状態を自動解除する

---

## 16. 要約規則

```text
Cause-Sideから観測する。
不明構造を類推で埋めない。
tau > 0の場合だけRを計算する。
R_warnで警告する。
R_handoffで人間へ委譲する。
R_irrevで不可逆遷移をラッチする。
R < 1.0の間は構造証言を継続する。
R_target >= 1.0で継続可能な破断後固定証言へ切り替える。
Effect-Side出力にCause-Side構造を書き換えさせない。
```

---

© M-Tokuni 2026
