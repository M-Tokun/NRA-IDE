---
id: DICT-NRA-IDE-EN-20260929
kind: dict
created: 2026-09-29
author: M-Tokuni
title: "NRA-IDE Dictionary (English Version)"
---

# NRA-IDE Dictionary (English Version)

**Version:** 1.0 (draft)  
**Author:** M-Tokuni  
**Document role:** A dictionary for looking up NRA-IDE terms, symbols, and fixed names. It neither creates nor changes canonical definitions  
**Paired Japanese version:** [NRA-IDE_Dictionary_JP.md](./NRA-IDE_Dictionary_JP.md)

---

## 0. About this dictionary

### 0.1 Role

This dictionary lets you look up, in one place, the meaning, notation, permitted uses, and common confusions of the terms, symbols, and fixed names (API and output names) used in NRA-IDE. It neither creates nor changes canonical definitions. Where meanings or symbol reservations conflict, the precedence order of `theory/AXIOMS.md` §16 and `FORMULA.md` §7 govern. This dictionary holds no reservation authority of its own. Where a term without a canonical definition is included, the source in the Meaning field states "the canon has no definition; this dictionary's organization of terms", keeping it distinct from canonical definitions.

Both the author and AI agents consult this dictionary before writing a term or symbol. When a new confusion is found, it is added with a date to the "Confusion notes" of the relevant entry, and a line is added to Section 5.

### 0.2 How to look things up

| What you are looking for | Section |
|---|---|
| An English term | Section 1, Terms (alphabetical) |
| A symbol ( $\delta$ , $\mathsf{Decl}$ , $\Delta$ , etc.) | Section 2, Symbols |
| A fixed name (`delta`, `irreversible_latched`, etc.) | Section 3, Fixed names |
| Index and label conventions | Section 4 |
| When what was confused | Section 5, Confusion log |

Each entry carries an **entry ID** shared with the Japanese version (e.g., `absorption-thickness`). The same entry in the two versions is linked by this ID. The ` ^ID` at the end of each entry's first list line is a block ID for jumping to the entry in Obsidian (the same as the entry ID; it shows as plain text on GitHub). Links to an entry are written in the `#^ID` form.

### 0.3 Fields of an entry

| Field | Content |
|---|---|
| Symbol / fixed name | The mathematical display, and the name in APIs and outputs |
| Type / unit | Structural quantity (Cause-Side), evaluation output, evaluation state, gauge, target state, declaration, map, index, record, or distinction of terms (an organization of terms outside the canon); and the unit |
| Meaning | A summary of the canonical definition and its source. The source governs |
| Origin / permitted uses / prohibited uses | Where the value comes from, and where it may or may not be used as input |
| Notation | How it is written in this repository |
| Confusion notes | Past confusions (dated) |
| Reading risk | Meanings an English reader may wrongly take. Marked [Confirmed] or [Unconfirmed] |
| Related | Related entries |

### 0.4 Naming precedence

1. Canonical notation in `theory/AXIOMS.md`
2. Machine-readable names in `theory/axioms.json`
3. Public arguments and output fields of the normative reference implementation (`nra-core/foundations/NRA-IDE_Architecture_public.py`)
4. Symbol reservations in `FORMULA.md`
5. Only where no name exists, a new fixed name is proposed

Temporary variables used only inside an implementation (for example, the internal `ratio` in the reference implementation) are distinguished from public fixed names.

### 0.5 General notation rules

**Typeface** (ISO 80000-2; recommended for new writing)

| Kind | Typeface | Examples |
|---|---|---|
| Variables and physical quantities | Italic | $\delta$ , $\tau$ , $q_n$ , $x$ |
| Mathematical operators and predefined functions | Upright | $\mathrm{d}$ (differential), $\partial$ , $\int$ , $\sum$ , $\prod$ , $\sin$ , $\ln$ , $\exp$ , $\lim$ , $\max$ |
| Subscripts that are variables | Italic | $i$ in $\sum_i x_i$ ; $e$ in $\tau^{[e]}$ |
| Subscripts that are names or descriptions (labels) | Upright | $R_{\mathrm{warn}}$ , $\tau_{\mathrm{upper}}$ , $q^{\mathrm{temp}}$ |
| Dimensions | Upright sans-serif capitals | length $\mathsf{L}$ , mass $\mathsf{M}$ , time $\mathsf{T}$ , electric current $\mathsf{I}$ , thermodynamic temperature $\mathsf{\Theta}$ , amount of substance $\mathsf{N}$ , luminous intensity $\mathsf{J}$ |
| Writing a dimension | Square brackets | $[F]=\mathsf{L}\,\mathsf{M}\,\mathsf{T}^{-2}$ ; a dimensionless quantity has $[Z]=1$ |

**Repository rule**: within the same document or implementation, distinct meanings must not be distinguished solely by font, letter case, typeface, or decoration. Distinct meanings use distinct base names. Standard mathematical operators, labels, and dimension symbols are outside this rule. The rule is normative in `FORMULA.md` §7 (FORMULA v2.2, 2026-09-30).

**Notation of this repository**: the current practice of writing the differential $d$ and the dimension symbols $X$ and $T$ in italic (FORMULA §4.7, §5.2; AXIOMS §5) is accepted. Not letting typeface carry meaning (FORMULA §7) takes priority, and the typeface table above (ISO 80000-2) is a recommendation for new writing. The residual in FORMULA §5, formerly $r$ (distinguished from the boundary approach ratio $R$ only by case), was renamed to $\xi$ (2026-09-30).

### 0.6 Marks for "Reading risk"

- [Confirmed]: confirmed by the author
- [Unconfirmed]: proposed by AI; awaiting the author's confirmation

---

## 1. Terms (alphabetical)

<a id="absorption-thickness"></a>
### Absorption Thickness
- Japanese: [吸収厚み](./NRA-IDE_Dictionary_JP.md#^absorption-thickness) ^absorption-thickness
- Symbol / fixed name: $\tau$ / `tau` (output `observed_tau`)
- Type / unit: structural quantity (Cause-Side); $u$
- Meaning: the thickness with which a structure can absorb accumulated deviation; the total width from the reference to rupture. Source: AXIOMS §4, §7; FORMULA §1
- Origin: Cause-Side observation, a transformation rule fixed before evaluation, or the addition of a structural element (measured at the time of addition)
- Permitted uses: computing $R$ , physical laws of the target, structural testimony, audit
- Prohibited uses: increase as spontaneous recovery; update by evaluation outputs
- Notation: the whole structure is $\tau$ ; per element $\tau^{[e]}$ ; at the start of evaluation $\tau_0$
- Confusion notes:
  - Do not confuse with the remainder. The remainder is the [Remaining Absorption Margin](#^remaining-absorption-margin) $M_\tau$ (2026-09-26)
  - The only route of increase is the addition of a structural element. Do not write "replenishment" or "repair" (2026-09-29)
  - Do not subtract a temporarily narrowed width from the effective thickness (→ [Temporary Reversible Deviation](#^temporary-reversible-deviation)) (2026-09-29)
- Reading risk [Unconfirmed]: do not read "thickness" as the physical thickness of a plate, or "absorption" in the chemical sense. It is the width within which accumulated deviation can be received
- Related: [Declared Thickness](#^declared-thickness), [Effective Thickness](#^effective-thickness), [Addition of a Structural Element](#^structural-element-addition)

<a id="accumulated-deviation"></a>
### Accumulated Deviation
- Japanese: [蓄積ズレ](./NRA-IDE_Dictionary_JP.md#^accumulated-deviation) ^accumulated-deviation
- Symbol / fixed name: $\delta$ / `delta` (output `observed_delta`)
- Type / unit: structural quantity (Cause-Side); $u$
- Meaning: the deviation measured from a reference state fixed before evaluation, in the direction of the declared rupture. It consists of a reversible component and residual deviation, and carries history because the reference is not moved. Source: AXIOMS §4, §5; FORMULA §1
- Prohibited uses: update by values derived from Effect-Side (reverse derivation A)
- Confusion notes: the canon did not state how "delta is not merely an instantaneous value" relates to "it contains a reversible component that decreases when the action is removed" (settled in v2.2; 2026-09-28)
- Reading risk [Unconfirmed]: do not read "deviation" as the statistical deviation (standard deviation)
- Related: [Reversible Deviation](#^reversible-deviation), [Residual Deviation](#^residual-deviation), [Reference State](#^reference-state)

<a id="action-penetration-term"></a>
### Action Penetration Term
- Japanese: [作用進入項](./NRA-IDE_Dictionary_JP.md#^action-penetration-term) ^action-penetration-term
- Symbol / fixed name: $\Delta q_n/\tau_n$
- Type: term arrangement outside the canon (dimensionless)
- Meaning: the part of the increment $R_n-R_{n-1}$ of the Primary Formula due to the increment $\Delta q_n$ of the reversible component produced by the action $a_n$. Its sign can be positive or negative. Source: no definition in the canon; this dictionary's term arrangement (draft). \"Penetration term\" is a term of the note in FORMULA §4.7
- Notation: the first term of the increment decomposition (Eq. 3 of the draft). $\Delta q_n$ is divided by $\tau_n$ (after the update), even when the composition is updated at the same time
- Confusion notes:
  - It is not the action $a_n$ itself. It is $\Delta q_n$, produced by $a_n$, divided by $\tau_n$ (2026-11-16)
  - The first version of the draft called it \"reversible penetration term\". The name \"reversible penetration\" shares its root with the earlier name rejected in the confusion notes of [Reversible Deviation](#^reversible-deviation), so it was changed (2026-11-16)
- Reading risk [Unconfirmed]: \"penetration\" is easily read as piercing or intrusion. Here it means the part of the increment of $R$ contributed by an increase of accumulated deviation (the penetration term of FORMULA §4.7)
- Related: [Applied Action](#^applied-action), [Reversible Deviation](#^reversible-deviation), [Residual Penetration Term](#^residual-penetration-term), [Boundary-Approach Ratio](#^boundary-approach-ratio)

<a id="active-elements"></a>
### Active Elements
- Japanese: [構成](./NRA-IDE_Dictionary_JP.md#^active-elements) ^active-elements
- Symbol / fixed name: $\mathsf{Active}_n$ / `active_elements`
- Type: set
- Meaning: the set of structural elements included in the evaluation target at step $n$ (added and not yet removed). Source: FORMULA §0.5.4
- Confusion notes:
  - it differed from the instantaneous classification $C_0$ and link conditions C1–C4 only by typeface and case; the classification and the conditions were renamed (2026-09-29)
  - it was formerly written $\mathcal{C}_n$; after AXIOMS v2.4 made constraint $C$ a canonical symbol, the two differed only by decoration, so this side was renamed (2026-09-29)
- Related: [Thickness Composition Rule](#^thickness-composition-rule), [Structural Element](#^structural-element)

<a id="structural-element-addition"></a>
### Addition of a Structural Element
- Japanese: [構造要素の付加](./NRA-IDE_Dictionary_JP.md#^structural-element-addition) ^structural-element-addition
- Meaning: adding a new structural element to the evaluation target; the only route by which absorption thickness increases. It does not restore the thickness of existing elements. The thickness of an added element is determined by Cause-Side measurement at the time of addition; the combining rule is fixed before evaluation. The agent does not matter (human reinforcement, biological repair). Source: AXIOMS §7, §8
- Prohibited uses: accepting, on the basis of $R$ alone, that an addition has been physically completed or that thickness has increased ( $R$ may trigger a pre-fixed reinforcement operation)
- Confusion notes:
  - Six expressions such as "external replenishment", "exogenous replenishment", "exogenous repair event", and "exogenous restoration operation" coexisted and could be read as something existing returning (2026-09-29)
  - Do not read build-up welding as "the degradation returned"; it is the addition of an element (the repair material) (2026-09-29)
  - Even if reinforcement makes the whole thickness exceed $\tau_0$ , it is not restoration to the initial structure (2026-09-29)
- Reading risk [Unconfirmed]: do not read "addition" as arithmetic addition of numbers
- Related: [Absorption Thickness](#^absorption-thickness), [Removal of a Structural Element](#^structural-element-removal), [Replenishment](#^replenishment), [Repair](#^repair)

<a id="allowable-range"></a>
### Allowable Range
- Japanese: [許容範囲](./NRA-IDE_Dictionary_JP.md#^allowable-range) ^allowable-range
- Type: declaration (fixed before evaluation)
- Meaning: the range within which states or functions are regarded as matching in a reproducibility judgment; fixed before evaluation. Source: AXIOMS §2 supplement
- Notation: the canon does not fix the value; it is set by the standards of the domain, the research community, a society, and so on (AXIOMS §15). The canon fixes only three things: it is set before evaluation, it is not rewritten from the judgment result, and it is a quantity distinct from absorption thickness $\tau$. The roles differ: the allowable range is an external criterion used for the judgment, whereas $\tau$ is the thickness with which a structure absorbs accumulated deviation (AXIOMS §4)
- Confusion notes: while the supplement was drafted, it was noticed that the allowable range could be read as the same quantity as $\tau$; $\tau$ is not a semantic tolerance width (AXIOMS §4) (2026-11-08). "Tolerance" was not adopted, because it is easily read as fault tolerance or as a single-value deviation (2026-11-08)
- Reading risk [Confirmed]: "allowable range" matches the Japanese 「範囲」 literally. Its weaknesses are that the term does not say what is ranged, and that it can be read as an operating range of a device. Based on the answers of five AI assistants (2026-11-08)
- Related: [Absorption Thickness](#^absorption-thickness), [Reverse Derivation](#^reverse-derivation)

<a id="applied-action"></a>
### Applied Action
- Japanese: [作用](./NRA-IDE_Dictionary_JP.md#^applied-action) ^applied-action
- Symbol / fixed name: $a_n$ / `applied_action`
- Type: input to the target (an observed physical event)
- Meaning: the action applied to the structure at that step. The effect of conditions that temporarily narrow the receiving width (the temporary reversible deviation) is also allocated here. Source: FORMULA §0.5.3
- Confusion notes:
  - before/after in Proposition 2 were written $a$ , $b$ , and the two structures in Proposition 4 $\lambda_a$ , $\lambda_b$ , reusing the letter of the action (2026-09-29)
  - do not confuse with the [Constraint](#^external-constraint) $C$ (an external condition). $C$ is not an allocation target; when its effect appears only in $\Delta\lambda_n$ or in the gauge, it does not appear in $a_n$ (2026-09-30)
- Related: [Reversible Deviation](#^reversible-deviation), [Constraint](#^external-constraint)

<a id="boundary-approach-ratio"></a>
### Boundary Approach Ratio
- Japanese: [境界接近比](./NRA-IDE_Dictionary_JP.md#^boundary-approach-ratio) ^boundary-approach-ratio
- Symbol / fixed name: $R=\delta/\tau$ / `R` ( $R_{\mathrm{target}}$ when the target is made explicit)
- Type / unit: evaluation output; dimensionless
- Meaning: the approach ratio to the structural rupture boundary; higher means more dangerous. Source: AXIOMS §5; FORMULA §1
- Permitted uses: state classification, the irreversible latch, audit, structural testimony, pre-fixed physical-control commands. Into another target's thresholds or effective gate widths only in the safe-side direction and without a return path (AXIOMS §14)
- Prohibited uses: the gauge of the same target (reverse derivation B); target states
- Notation: when a physical law depends on a load ratio, compute it inside the law directly from Cause-Side $\delta$ and $\tau$ and write $g(\delta,\tau,\dots)$ . Do not name that ratio $R$
- Confusion notes:
  - The permitted uses were once written too narrowly as "only thresholds, gates, and physical control" (2026-09-29). The correct scope is above
  - Another structure's $R^{(i)}$ had been fed directly into this structure's degradation (2026-09-29). What enters is the observed physical event
  - Do not reuse it as a safety score or retention rate (AXIOMS §5)
- Reading risk [Unconfirmed]: some docs translate it as "structural ratio", which diverges from FORMULA
- Related: [Evaluation Output](#^evaluation-output), [Reverse Derivation](#^reverse-derivation)

<a id="warning-threshold"></a>
### Boundary Warning Point
- Japanese: [境界接近警告点](./NRA-IDE_Dictionary_JP.md#^warning-threshold) ^warning-threshold
- Symbol / fixed name: $R_{\mathrm{warn}}$ / `r_warn` (output `thresholds.R_warn`)
- Type: gauge (threshold)
- Meaning: the point at which boundary-approach warning starts. Source: AXIOMS §9, §10.2
- Prohibited uses: change by evaluation outputs
- Related: [Pre-Boundary Human Handoff Point](#^handoff-threshold), [Irreversible Transition Onset](#^irreversible-threshold)

<a id="boundary-reach-condition"></a>
### Boundary-Reach Condition
- Japanese: [境界到達条件](./NRA-IDE_Dictionary_JP.md#^boundary-reach-condition) ^boundary-reach-condition
- Symbol / fixed name: $m_{\theta,n}\le\Delta\delta_{n+1}-\theta\,\Delta\tau_{n+1}$
- Type: term arrangement outside the canon (unit $u$)
- Meaning: the necessary and sufficient condition for reaching the threshold $\theta$ at the next update (that is, $R_{n+1}\ge\theta$; for $\tau_{n+1}>0$). The current [Threshold Margin](#^threshold-margin) $m_{\theta,n}$ is at most the increase in deviation $\Delta\delta_{n+1}$ minus $\theta\,\Delta\tau_{n+1}$. Source: no definition in the canon; this dictionary's term arrangement (Eq. 4 of the extended-formula system)
- Notation: the current balance $m_{\theta,n}$ is placed on the left-hand side (Rule 1 of the formula placement rules)
- Confusion notes: it is not a prediction of the time or size of the next event. It compares the currently fixed margin with an amount that would arise at the next update (2026-11-18)
- Related: [Threshold Margin](#^threshold-margin), [Boundary Approach Ratio](#^boundary-approach-ratio)

<a id="branch-point"></a>
### Branch Point
- Japanese: [分岐口](./NRA-IDE_Dictionary_JP.md#^branch-point) ^branch-point
- Type: term arrangement outside the canon (structure of a procedure)
- Meaning: in the line-numbered route, a branch that leaves the normal calculation. Each branch proceeds one way to a single fixed end and does not return to the original route. Each branch has its own place to keep unknowns and misfits. Source: no definition in the canon; this dictionary's term arrangement
- Notation: Stage 0 of the extended-formula system, lines 90 to 94 of the line-numbered route
- Confusion notes: writing "exit" makes it read as if there were only one end. A branch point is the entrance of a branch, and there may be several. When a branch is settled by the inner handling, only that branch can be removed (2026-11-18)
- Reading risk [Unconfirmed]: the English "branch" tends to be read as a conditional branch of a program. Here it means a fork that leaves the normal calculation
- Related: [Confession](#^confession), [Not Observable](#^not-observable), [Out of Domain](#^out-of-domain)

<a id="complete-rupture-boundary"></a>
### Complete Rupture Boundary
- Japanese: [完全破断境界](./NRA-IDE_Dictionary_JP.md#^complete-rupture-boundary) ^complete-rupture-boundary
- Symbol / fixed name: $R=1.0$ / `RUPTURE_BOUNDARY` (state name)
- Meaning: the boundary at which the remaining absorption margin of the target declared before evaluation is exhausted. Source: AXIOMS §9, §10.5
- Confusion notes: do not equate the rupture of a part with the rupture of the whole (a part's rupture is an event for the whole). Do not reinterpret $\tau=0$ as complete rupture (→ [Out of Domain](#^out-of-domain))
- Related: [Boundary Approach Ratio](#^boundary-approach-ratio)

<a id="composition-term"></a>
### Composition Term
- Japanese: [構成変化項](./NRA-IDE_Dictionary_JP.md#^composition-term) ^composition-term
- Symbol / fixed name: $-R_{n-1}\,\Delta\tau^{\mathrm{comp}}_n/\tau_n$
- Type: term arrangement outside the canon (dimensionless)
- Meaning: the part of the increment of the Primary Formula due to the change of thickness $\Delta\tau^{\mathrm{comp}}_n$ caused by addition or removal of a structural element (an update of the [Active Elements](#^active-elements)). Addition lowers $R$; removal raises it. Source: no definition in the canon; this dictionary's term arrangement (draft). Absorption thickness increases only through addition of a structural element (AXIOMS §7)
- Notation: the fourth term of the increment decomposition (Eq. 3 of the draft). $\Delta\tau^{\mathrm{comp}}_n=\tau_n-\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_{n-1}}\bigr)$. The superscript comp is a label and is set upright
- Confusion notes: it is the change of the composition ($\mathsf{Active}_n$). It is not the [Thickness Composition Rule](#^thickness-composition-rule) $\mathrm{Comp}_\tau$ (the rule that determines the thickness of the whole from the element thicknesses). The English \"composition\" covers both, so the term is written Composition Term and the rule Thickness Composition Rule (2026-11-16)
- Related: [Active Elements](#^active-elements), [Addition of a Structural Element](#^structural-element-addition), [Removal of a Structural Element](#^structural-element-removal), [Degradation Contraction Term](#^degradation-contraction-term)

<a id="confession"></a>
### Confession
- Japanese: [告白](./NRA-IDE_Dictionary_JP.md#^confession) ^confession
- Fixed name: `CONFESSION` (output `status`)
- Type: classification (a stop signal for the unknown)
- Meaning: output when a required variable, unit, time, provenance, target, or domain rule is unknown; when a value is invalid or non-finite; or when Cause-Side and Effect-Side cannot be distinguished. Source: AXIOMS §6, §10.6
- Prohibited uses: reporting a known danger approach or a known state transition
- Reading risk [Unconfirmed]: do not read "confession" in its religious or legal sense. It is a stop signal that structures the unknown
- Related: [Not Observable](#^not-observable)

<a id="external-constraint"></a>
### Constraint
- Japanese: [制約](./NRA-IDE_Dictionary_JP.md#^external-constraint) ^external-constraint
- Symbol / fixed name: $C$ / `external_constraint`
- Type: auxiliary structural quantity (Cause-Side)
- Meaning: an external load, restraint, or environmental condition acting on the target structure. A quantity with a value $C_n$ at each step, as a component of the observation $o_n$ . What counts as $C$ (kind, source, unit, conversion rule) is written in words in the evaluation declaration. Source: AXIOMS §4.5, FORMULA §7
- Origin: Cause-Side observation; transformation rules fixed before evaluation
- Prohibited uses: obtaining it from evaluation outputs ( $R$ , the canonical state, the irreversible latch, or their aggregates); direct allocation into accumulated deviation or absorption thickness (allocation is to exactly one of $a_n$ , $\Delta p_n$ , $\Delta\lambda_n$ )
- Confusion notes:
  - it differed from the former symbol $\mathcal{C}_n$ of active elements only by decoration; the active-elements side was renamed to $\mathsf{Active}_n$ (2026-09-29)
  - distinguish it from "constraint" as a general word meaning a condition; for example, "the constraint $\tau_{\mathrm{restored}}<\tau_0$ " means a condition (2026-09-29)
  - $C$ is a condition; the [Applied Action](#^applied-action) $a_n$ is an allocated action. What is allocated into $\delta$ or $\tau$ is exactly one of $a_n$ , $\Delta p_n$ , $\Delta\lambda_n$ ; $C$ is never an allocation target. The same factor (such as temperature) may appear in both $C$ and $a_n$ without double counting (2026-09-30)
- Reading risk [Unconfirmed]: English constraint is easily read as a constraint in optimization. Here it is a load acting from outside
- Related: [Applied Action](#^applied-action), [Active Elements](#^active-elements), [Evaluation Declaration](#^evaluation-declaration)

<a id="cumulative-balance-equation"></a>
### Cumulative Balance Equation
- Japanese: [累積収支式](./NRA-IDE_Dictionary_JP.md#^cumulative-balance-equation) ^cumulative-balance-equation
- Symbol / fixed name: $m_{\theta,n}=m_{\theta,0}-\sum_{j=1}^{n}\Delta q_j-\sum_{j=1}^{n}\Delta p_j+\theta\sum_{j=1}^{n}\Delta\tau^{\mathrm{deg}}_j+\theta\sum_{j=1}^{n}\Delta\tau^{\mathrm{comp}}_j$
- Type: term arrangement outside the canon (unit $u$)
- Meaning: the equation that expresses the current margin as the [Threshold Margin](#^threshold-margin) at the base point $n=0$ minus the accumulation of four contributions (the change of the reversible component, the increment of the residual, the thickness change under the old composition, and the composition update). Source: no definition in the canon; this dictionary's term arrangement (Eq. 3 of the extended-formula system)
- Permitted use: only when the breakdown could be computed at every step $j=1,\dots,n$
- Confusion notes: do not reduce it to the difference of the two end points and erase the intermediate steps. The fact that the [Irreversible Latch](#^irreversible-latch) caught at an intermediate step would disappear (2026-11-18)
- Related: [Threshold Margin](#^threshold-margin), [Event History](#^event-history), [Irreversible Latch](#^irreversible-latch)

<a id="decision-sufficient-state"></a>
### Decision-Sufficient State
- Japanese: [判定用十分状態](./NRA-IDE_Dictionary_JP.md#^decision-sufficient-state) ^decision-sufficient-state
- Symbol / fixed name: $Z_n$ / `decision_sufficient_state`
- Type: a record with named fields
- Meaning: a state sufficient to determine subsequent classifications. Fields: `residual_deviation`, `active_elements` (per element `declared_tau`, `degradation_fraction`, and `domain_memory` if needed), `irreversible_latched`, and if needed `reversible_state` and `domain_global_memory`
- Notation: not a positional tuple. The update rules take only the physical state (excluding the latch) as input
- Confusion notes: the tuple $(p,\lambda,\ell)$ was insufficient once elements became plural (2026-09-29). The update rules had been written with the latch as an input (2026-09-29)
- Related: [Event History](#^event-history)

<a id="declaration-misfit"></a>
### Declaration Misfit
- Japanese: [宣言不適合](./NRA-IDE_Dictionary_JP.md#^declaration-misfit) ^declaration-misfit
- Type: term arrangement outside the canon (result of a judgment)
- Meaning: the state in which the values are fixed but one of $q_n<0$, $\Delta p_n<0$, $\Delta\lambda^{[e]}_n<0$ holds. It shows that the declared $\sigma$ or $\mathsf{Alloc}$ does not fit the target. Source: FORMULA §0.5.3 (a violation of $q_n\ge0$ shows that the declaration does not fit the target). The term is this dictionary's arrangement
- Notation: Stage 0 of the extended-formula system, lines 35 and 94 of the line-numbered route
- Confusion notes:
  - It is distinct from invalid or unknown data ([Confession](#^confession)). An external judge decides which applies (2026-11-18)
  - A new $\sigma$ or $\mathsf{Alloc}$ is fixed by Cause-Side measurement, not from the evaluation output $R$ or the canonical state ([Reverse Derivation](#^reverse-derivation)) (2026-11-18)
- Reading risk [Unconfirmed]: "misfit" may be read as a defect of the target or the measurement. Here it means that the declaration (the rule) does not fit the target
- Related: [Confession](#^confession), [Observation Projection Rule](#^observation-projection-rule), [Event Allocation Rule](#^event-allocation-rule), [Evaluation Declaration](#^evaluation-declaration)

<a id="declared-thickness"></a>
### Declared Thickness
- Japanese: [宣言厚み](./NRA-IDE_Dictionary_JP.md#^declared-thickness) ^declared-thickness
- Symbol / fixed name: $\tau_0$ / `initial_tau` (argument of `DynamicTauEngine` in the reference implementation)
- Type / unit: structural quantity (Cause-Side); $u$
- Meaning: the absorption thickness of the whole structure at the start of evaluation (before transition). With several elements, $\tau_0=\mathrm{Comp}_\tau\bigl((\tau^{[e]}_0)_{e\in\mathsf{Active}_0}\bigr)$ . Source: AXIOMS §7 (initial absorption thickness), §8 (baseline absorption thickness); FORMULA §0.5.1, §0.5.4
- Confusion notes: writing it as "a special form for a single element only" diverged from the canon (2026-09-29)
- Related: [Absorption Thickness](#^absorption-thickness), [Restored Absorption Thickness](#^restored-thickness)

<a id="degradation-contraction-term"></a>
### Degradation Contraction Term
- Japanese: [劣化縮小項](./NRA-IDE_Dictionary_JP.md#^degradation-contraction-term) ^degradation-contraction-term
- Symbol / fixed name: $R_{n-1}(-\Delta\tau^{\mathrm{deg}}_n)/\tau_n$
- Type: term arrangement outside the canon (dimensionless)
- Meaning: the part of the increment of the Primary Formula due to the change of thickness $\Delta\tau^{\mathrm{deg}}_n\le0$ that occurs when the composition is kept at $n-1$ (through an increase of the degradation fraction). Its sign is non-negative. It cannot be undone during evaluation. Source: no definition in the canon; this dictionary's term arrangement (draft). \"Contraction term\" is a term of the note in FORMULA §4.7
- Notation: the third term of the increment decomposition (Eq. 3 of the draft). $\Delta\tau^{\mathrm{deg}}_n=\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_{n-1}}\bigr)-\tau_{n-1}$. The superscript deg is a label and is set upright (0.5); the italic $\lambda$ of the degradation fraction is not used
- Confusion notes: it does not include the change of thickness due to addition or removal of a structural element. That is the [Composition Term](#^composition-term) (2026-11-16)
- Related: [Degradation Fraction](#^degradation-fraction), [Effective Thickness](#^effective-thickness), [Composition Term](#^composition-term)

<a id="degradation-fraction"></a>
### Degradation Fraction
- Japanese: [劣化度](./NRA-IDE_Dictionary_JP.md#^degradation-fraction) ^degradation-fraction
- Symbol / fixed name: $\lambda^{[e]}_n$ / `element_degradation_fraction` ( $\lambda_n$ for a single element)
- Type: target state (dimensionless, $0\le\lambda\le1$ )
- Meaning: the fraction of an element's thickness that has been lost; $\tau^{[e]}_n=(1-\lambda^{[e]}_n)\tau^{[e]}_0$ . It does not decrease during an evaluation. Source: FORMULA §0.5.4
- Notation: general formulas use per-element $\lambda^{[e]}_n$ ; $\lambda_n$ is used only in single-element formulas
- Confusion notes: after elements became plural, the single-element $\lambda_n$ and $\tau_0$ continued to be used as the whole state, which spread to the primary formula, the lemmas, and Proposition 5 (2026-09-29)
- Related: [Structural Element](#^structural-element)

<a id="dominant-side"></a>
### Dominant Side
- Japanese: [支配側](./NRA-IDE_Dictionary_JP.md#^dominant-side) ^dominant-side
- Symbol / fixed name: $D$ / `dominant_side`
- Type: auxiliary output
- Meaning: the side with the larger side-specific ratio. Source: FORMULA §4.6
- Confusion notes: the evaluation declaration had been written $\mathcal{D}$ , differing only by typeface. The declaration was renamed $\mathsf{Decl}$ (2026-09-29)

<a id="double-fluctuation"></a>
### Double Fluctuation
- Japanese: [二重ゆらぎ](./NRA-IDE_Dictionary_JP.md#^double-fluctuation) ^double-fluctuation
- Symbol / fixed name: $d\delta/dt>0\land d\tau/dt<0$ (in discrete time, $\Delta\delta_n>0\land\Delta\tau_n<0$ ) / inputs `d_delta_dt`, `d_tau_dt`; outputs `DETECTED`, `NOT_DETECTED`, `NOT_OBSERVABLE`
- Type / unit: evaluation output (detection result). Its inputs are Cause-Side rates of change. The reference implementation and AXIOMS §10.2 treat it as an output field (the evaluation outputs AXIOMS §14 names explicitly are $R$, the canonical state, and the irreversible latch)
- Meaning: for the same evaluation target, the increase of accumulated deviation $\delta$ and the decrease of absorption thickness $\tau$ hold at the same time. The canonical detection condition of the Secondary Formula (Dual-Fluctuation Formula), not the whole Secondary Formula. Source: AXIOMS §5; FORMULA §4 and §4.7
- Origin: direct observations, or a derivative or difference rule fixed before evaluation
- Permitted uses: an item disclosed with the boundary-approach warning (BOUNDARY_WARNING), structural testimony, audit
- Prohibited uses: directly classifying or replacing the canonical state (the state is classified by thresholds of $R$; AXIOMS §5 and §10); redefining $R$ (AXIOMS §5); the gauge of the same target (reverse derivation B)
- Notation: always include the output field. When not observable, output `NOT_OBSERVABLE` with the missing-data reason, and read it neither as stability or safety nor as CONFESSION (AXIOMS §10.2). If it holds, $R$ increases, but an increase of $R$ does not imply that it holds (FORMULA §4.7 note: penetration and contraction terms)
- Confusion notes:
  - In the October paper series, the method name "double-fluctuation nominal calculation" (SPSA perturbation and shot noise) shared this name. It was renamed "few-shot SPSA nominal calculation" (2026-10-22)
  - It was expected to warn of boundary approach earlier than the trend of $R$. In a preliminary calculation it fired at the same time, and what it did was distinguish deterioration from both sides (2026-10-23)
- Reading risk [Unconfirmed]: English "fluctuation" is easily read as random variation or noise. Here it means two defined quantities changing in fixed directions at the same time. In the canonical English, the formula is called the Dual-Fluctuation Formula and the detection condition the Double-Fluctuation Detection Condition (FORMULA §4 and §4.7)
- Related: [Accumulated Deviation](#^accumulated-deviation), [Absorption Thickness](#^absorption-thickness), [Boundary Approach Ratio](#^boundary-approach-ratio), [Not Observable](#^not-observable)

<a id="effective-thickness"></a>
### Effective Thickness
- Japanese: [実効厚み](./NRA-IDE_Dictionary_JP.md#^effective-thickness) ^effective-thickness
- Symbol: $\tau_n$
- Meaning: the thickness of the whole structure at step $n$ used in the primary formula. It does not increase without the addition of a structural element. Source: FORMULA §0.5.4
- Related: [Absorption Thickness](#^absorption-thickness), [Side-Specific Effective Gate Width](#^side-specific-gate-width)

<a id="entropy-quantity"></a>
### Entropy Quantity
- Japanese: [エントロピー相当量](./NRA-IDE_Dictionary_JP.md#^entropy-quantity) ^entropy-quantity
- Symbol / fixed name: $\mathrm{entropy}$ / `entropy_quantity`
- Type: auxiliary structural quantity (optional; Cause-Side)
- Meaning: a domain-specific entropy-like quantity, used only when a domain fixes its definition and calculation rule. Source: AXIOMS §4.5, FORMULA §7
- Origin: Cause-Side observation; transformation rules fixed before evaluation
- Prohibited uses: obtaining it from evaluation outputs ( $R$ , the canonical state, the irreversible latch, or their aggregates)
- Notation: do not write it as $S$ ( $S$ is [Structural Sensitivity](#^structural-sensitivity)). A remainder not carried to the next stage in a discrete transition is a separate concept called `entropy_export` (not a measurement of thermodynamic entropy; AXIOMS §4.5, docs Chapter 08)
- Reading risk [Unconfirmed]: easily read as a measured value of thermodynamic entropy
- Related: [Structural Sensitivity](#^structural-sensitivity)

<a id="evaluation-archive"></a>
### Evaluation Archive
- Japanese: [保管記録](./NRA-IDE_Dictionary_JP.md#^evaluation-archive) ^evaluation-archive
- Symbol / fixed name: $\mathsf{Archive}$ / `evaluation_archive`
- Meaning: the sequence of records of finished evaluations. Not rewritten
- Confusion notes: formerly written $\mathcal{A}$ , differing only by typeface from the photosynthesis rate $A$ in an example (2026-09-29)

<a id="evaluation-declaration"></a>
### Evaluation Declaration
- Japanese: [評価宣言](./NRA-IDE_Dictionary_JP.md#^evaluation-declaration) ^evaluation-declaration
- Symbol / fixed name: $\mathsf{Decl}$ / `evaluation_declaration`
- Type: declaration (fixed before evaluation)
- Meaning: the set of commitments fixed before computation begins. Required elements: target and rupture mode, unit, observations and provenance, thresholds, handling of missing or unobservable data, reference state, projection rule, allocation rule, declared thickness, composition rule. Optional elements: the mapping of the sequence of evaluations to structural continuity $\omega$ , and the identification of external conditions (constraint $C$ ). Source: FORMULA §0.5.1
- Confusion notes: formerly written $\mathcal{D}$ , differing only by typeface from the dominant side $D$ (2026-09-29)
- Related: [Evaluation Snapshot](#^evaluation-snapshot)

<a id="evaluation-gauge"></a>
### Evaluation Gauge
- Japanese: [計器](./NRA-IDE_Dictionary_JP.md#^evaluation-gauge) ^evaluation-gauge
- Symbol / fixed name: $\mathsf{Gauge}^{(\mathrm{self})}$ / `evaluation_gauge`
- Type: gauge record
- Meaning: the reference state, projection rule, thresholds, shape-transformation functions, smoothing coefficients, and effective gate widths that measure the target
- Prohibited uses: change by the evaluation outputs of the same target (reverse derivation B)
- Confusion notes: it was formerly written $\mathcal{K}^{(\mathrm{self})}$; it differed from the knee value $k$ of FORMULA §5.5 only by case and decoration, so it was renamed (2026-09-29)
- Related: [Reverse Derivation](#^reverse-derivation)

<a id="evaluation-output"></a>
### Evaluation Output
- Japanese: [評価出力](./NRA-IDE_Dictionary_JP.md#^evaluation-output) ^evaluation-output
- Symbol / fixed name: $\mathsf{Out}^{(\mathrm{self})}_n$ / `evaluation_output`
- Meaning: $R$ , the canonical state, and the irreversible latch. Neither Cause-Side observations nor Effect-Side artifacts; outputs computed from Cause-Side inputs by pre-fixed rules. Source: AXIOMS §14 (including side-specific ratios is the derivation document's reading)
- Permitted uses: audit, structural testimony, state classification, pre-fixed physical-control commands. Into another target's thresholds or effective gate widths only in the safe-side direction and without a return path
- Prohibited uses: the gauge of the same target (reverse derivation B); target states
- Notation: formerly written $\mathcal{Y}^{(\mathrm{self})}_n$. There was no collision, but it was renamed to align the notation of the three P9 categories (target state, gauge, evaluation output) (2026-09-29)
- Confusion notes: the permitted uses were once written too narrowly as "only thresholds, gates, and physical control" (2026-09-29)
- Related: [Boundary Approach Ratio](#^boundary-approach-ratio), [Reverse Derivation](#^reverse-derivation)

<a id="evaluation-snapshot"></a>
### Evaluation Snapshot
- Japanese: [評価スナップショット](./NRA-IDE_Dictionary_JP.md#^evaluation-snapshot) ^evaluation-snapshot
- Meaning: the set fixed for one evaluation: target, update authority, provenance, unit, time, transformation rule, threshold rule. New authorized Cause-Side observations may update the next snapshot. Source: FORMULA §6; AXIOMS §14
- Notation: when a new observation changes the declared thickness, do not treat it as an increase during the evaluation; redeclare it as the next evaluation snapshot
- Confusion notes: writing "the structure changed" invites "degeneration", and writing "remeasurement" invites "correction of the past". Write "the next evaluation snapshot" (2026-09-29)
- Related: [Evaluation Declaration](#^evaluation-declaration)

<a id="evaluation-state"></a>
### Evaluation State
- Japanese: [評価状態](./NRA-IDE_Dictionary_JP.md#^evaluation-state) ^evaluation-state
- Meaning: what is held as an evaluation output, such as the irreversible latch. Distinct from both the target's physical state and the event history
- Related: [Irreversible Latch](#^irreversible-latch), [Target Physical State](#^target-physical-state)

<a id="event"></a>
### Event
- Japanese: [事象](./NRA-IDE_Dictionary_JP.md#^event) ^event
- Type: distinction of terms (second layer: an occurrence cut out)
- Meaning: an occurrence cut out as an object of analysis or processing. What NRA-IDE treats is the event that occurred within reality (a real event); separation, merger, rupture, addition, and removal are such events. There are also events that are not real, such as an event in probability theory or a fictional occurrence. An event is not contained in a [Phenomenon](#^phenomenon), nor is a phenomenon contained in an event; they are overlapping, different views. Events are hard to quantify, and the whole of an ongoing event cannot be expressed by a single number. Source: the canon has no definition; this dictionary's organization of terms (provided by the user, 2026-11-12). The canonical [Observation Event](#^observation-event) (type: event record) matches the use of an event cut out as an object of processing
- Notation: distinguish talk about a real event from talk about its record (observation event). Averages, statistics, and inferences are not events
- Confusion notes:
  - The first draft of the judgment path / three-part set (2026-11-12 19:04) set "event ≠ record" in opposition, but the question to ask is not record or event but whether the event is a fact (2026-11-12)
  - Treating the average 20 of 10, 20, and 30 as a single event. The average 20 is a fact, but no occurrence called "20" happened at any time or to any target (2026-11-12)
  - Event was limited to occurrences within reality, and phenomenon was placed below event in a tree. An event also exists outside reality (an event in probability theory, a fictional occurrence), and a phenomenon is not contained in an event (rainbow, superconductivity, social phenomenon). Changed to a set diagram of overlapping, different views (2026-11-13)
- Reading risk:
  - [Confirmed] the translation is "event" (confirmed by the user, 2026-11-12)
  - [Unconfirmed] easily read as an event in informatics (event object, Event Sourcing). Here it means an occurrence within reality
- Related: [Observation Event](#^observation-event), [Phenomenon](#^phenomenon), [Fact](#^fact), [Event History](#^event-history)

<a id="event-allocation-rule"></a>
### Event Allocation Rule
- Japanese: [分解規則](./NRA-IDE_Dictionary_JP.md#^event-allocation-rule) ^event-allocation-rule
- Symbol / fixed name: $\mathsf{Alloc}$ / `event_allocation_rule`
- Type: map (fixed before evaluation)
- Meaning: the rule that counts each observed change in **exactly one** of: the action, the increment of residual deviation, or the increment of degradation (one change, one count). The context, authority, and provenance $\mathrm{ctx}_n$ are not a destination. Source: FORMULA §0.5.3
- Confusion notes: formerly written $\Lambda$ , differing only by case from the degradation fraction $\lambda$ (2026-09-29)
- Related: [Observation Event](#^observation-event)

<a id="event-history"></a>
### Event History
- Japanese: [経路履歴](./NRA-IDE_Dictionary_JP.md#^event-history) ^event-history
- Symbol / fixed name: $\mathsf{History}_n$ / `event_history`
- Type: testimony record
- Meaning: the record sequence of events $\mathrm{Ev}_1,\dots,\mathrm{Ev}_n$ . It always grows and is never rewritten
- Notation: appending is $\mathsf{History}_n=\mathsf{History}_{n-1}\oplus\mathrm{Ev}_n$ ; the number of records is $\#\mathsf{History}_n$
- Confusion notes:
  - Formerly written $\mathcal{H}_n$ , differing only by case and typeface from the shape-transformation function $h$ (2026-09-29)
  - The number of records was written with $\lvert\cdot\rvert$ , the same as the absolute value (2026-09-29)
  - Do not mix the event history (a record for testimony) with the physical state or the evaluation state (2026-09-29)
- Related: [Decision-Sufficient State](#^decision-sufficient-state)

<a id="existence"></a>
### Existence
- Japanese: [存在](./NRA-IDE_Dictionary_JP.md#^existence) ^existence
- Type: distinction of terms (first layer: the widest concept)
- Meaning: a superordinate concept including the physical, mathematical, ideal, past, and future; as wide as in quantum physics or Buddhism (answer of the user, 2026-11-12). It includes [Reality](#^reality), and there is existence outside reality (existence other than reality). The "existence" of the Nomological Ring Axiom "Existence is Generation." is read in this wide sense. Source: AXIOMS §2 (existence is not a static entity but continuous generation accompanied by history). The range is based on the user's answer
- Notation: distinguish it from reality (being physically and objectively genuine). Numbers, formulas, concepts, inferences, and the past exist but are not a physical reality (existence other than reality)
- Confusion notes: reading existence in the same range as reality makes numbers, formulas, concepts, and the past no longer exist. The category "existence other than reality" was set up to organize this in the second draft of the judgment path / three-part set (2026-11-12)
- Reading risk [Confirmed]: the translation is "existence" (confirmed by the user, 2026-11-12)
- Related: [Reality](#^reality), [Fact](#^fact)

<a id="fact"></a>
### Fact
- Japanese: [事実](./NRA-IDE_Dictionary_JP.md#^fact) ^fact
- Type: distinction of terms (a truth axis, not a layer)
- Meaning: the word that asks whether something is really so. Its contrasts are fiction, misperception, rumor, and guesswork. It lays over every layer: existence, event, and number. Source: the canon has no definition; this dictionary's organization of terms (provided by the user, 2026-11-12)
- Notation: write it paired with its object, as in "is the event a fact?" or "is the number a fact?". Being a record or being a number does not mean being non-fact. A correctly computed average is a fact, but it is not an [Event](#^event)
- Confusion notes: the first draft of the judgment path / three-part set (2026-11-12 19:04) wrote "fact/event" as one term, mixing the question of truth (fact) with the question of occurrence (event). Some wording could also be read as taking being a record or a number as a reason for being non-fact (2026-11-12)
- Reading risk [Confirmed]: the translation is "fact" (confirmed by the user, 2026-11-12)
- Related: [Event](#^event), [Reality](#^reality), [Existence](#^existence)

<a id="instantaneous-classification"></a>
### Instantaneous Classification
- Japanese: [瞬間分類](./NRA-IDE_Dictionary_JP.md#^instantaneous-classification) ^instantaneous-classification
- Symbol / fixed name: $\mathrm{Class}(R)$ / `instantaneous_classification`
- Meaning: the canonical classification by the interval of a valid $R$ (before the latch is applied)
- Confusion notes: formerly written $C_0(R)$ (2026-09-29)
- Related: [Target Boundary State](#^target-state)

<a id="inverse-projection"></a>
### Inverse Projection
- Japanese: [逆射影](./NRA-IDE_Dictionary_JP.md#^inverse-projection) ^inverse-projection
- Symbol: $\Pi^{-1}$
- Meaning: the name of a prohibited reverse path. Not the mathematical inverse map of the projection $\Pi$ . Source: SANDWICH_ARCH §8.3, §8.4
- Reading risk [Unconfirmed]: do not read it as the inverse of a linear-algebra projection
- Related: [Projection](#^projection), [Reverse Derivation](#^reverse-derivation)

<a id="irreversible-latch"></a>
### Irreversible Latch
- Japanese: [不可逆ラッチ](./NRA-IDE_Dictionary_JP.md#^irreversible-latch) ^irreversible-latch
- Symbol / fixed name: $\ell_n$ / `irreversible_latched`
- Type: evaluation state (Boolean)
- Meaning: once $R_{\mathrm{irrev}}$ is reached, it is not released automatically; $\ell_n=\ell_{n-1}\lor\mathbf{1}\{R_n\ge R_{\mathrm{irrev}}\}$ . Source: AXIOMS §10.4
- Notation: the fixed name is `irreversible_latched` (not `irreversible_latch`)
- Confusion notes: it is not released automatically by repair or addition. When redeclaring, state in the new declaration that the previous evaluation was latched (2026-09-29). Do not use it as an input to physical laws (2026-09-29). It is not released when an input becomes unknown. Do not read an unknown latch value as "unlatched" (2026-12-24)
- Reading risk [Unconfirmed]: do not read "latch" as an electronic latch that can be reset
- Related: [Irreversible Transition Onset](#^irreversible-threshold)

<a id="irreversible-threshold"></a>
### Irreversible Transition Onset
- Japanese: [不可逆遷移開始点](./NRA-IDE_Dictionary_JP.md#^irreversible-threshold) ^irreversible-threshold
- Symbol / fixed name: $R_{\mathrm{irrev}}$ / `r_irrev` (output `thresholds.R_irrev`)
- Type: gauge (threshold)
- Meaning: the point of entry into irreversible transition, after which the original structural state cannot be returned to; $R_{\mathrm{handoff}}<R_{\mathrm{irrev}}<1.0$ . Source: AXIOMS §9, §10.4

<a id="ledger-record-fields"></a>
### Ledger Record Fields
- Japanese: [台帳記録欄](./NRA-IDE_Dictionary_JP.md#^ledger-record-fields) ^ledger-record-fields
- Symbol / fixed name: `declaration_id`, `event_history`, `target_physical_state`, `evaluation_state`, `uncarried_remainder`, `required_unknowns`, `declared_out_of_scope`
- Type: term arrangement outside the canon (record)
- Meaning: named fields that hold, for each update number $n$, the evaluation declaration, the event history, the target state, the evaluation state, the remainder not carried over, the required unknowns, and the declared out-of-scope items, without mixing them into one number. Source: no definition in the canon; this dictionary arranges it as an extended record of the [Decision-Sufficient State](#^decision-sufficient-state)
- Confusion notes: it is not the decision-sufficient state $Z_n$ itself. $Z_n$ is the pair of the physical state and the evaluation state; the ledger record fields add the event history, the remainder, and the unknowns to it (2026-11-18)
- Reading risk [Unconfirmed]: "ledger" may be read as an accounting book, that is, a record of money. Here it means a record that keeps quantities in the unit $u$ and the unknowns and remainders in separate fields
- Related: [Decision-Sufficient State](#^decision-sufficient-state), [Event History](#^event-history), [Residual](#^residual), [Not Observable](#^not-observable)

<a id="not-observable"></a>
### Not Observable
- Japanese: [観測不能](./NRA-IDE_Dictionary_JP.md#^not-observable) ^not-observable
- Fixed name: `NOT_OBSERVABLE`
- Type: observation-channel state
- Meaning: no value can be obtained from the observation path. Output together with the reason for the missing data. Source: AXIOMS §10.2, §11.1, §11.2
- Prohibited uses: reinterpretation as CONFESSION; filling as zero, stable, or recovered
- Confusion notes: an unobservable event had been sent to CONFESSION (2026-09-28). Conversely, inputs with unknown target, unit, or provenance had once been sent to missing-data handling (2026-09-28)
- Related: [Confession](#^confession)

<a id="observation-event"></a>
### Observation Event
- Japanese: [観測事象](./NRA-IDE_Dictionary_JP.md#^observation-event) ^observation-event
- Symbol / fixed name: $\mathrm{Ev}_n$ / `observation_event`
- Type: event record (target, value, unit, provenance, time, uncertainty, order, observation path)
- Meaning: the event at update step $n$ . It advances the state from $n-1$ to $n$ . Source: FORMULA §0.5.2
- Notation: write $\mathrm{Ev}$ . $E$ is not used, so that it is not distinguished from the structural element $e$ only by case
- Confusion notes: $E_n$ and the element index $e$ differed only by case (2026-09-29)
- Related: [Event History](#^event-history), [Event Allocation Rule](#^event-allocation-rule)

<a id="observation-projection-rule"></a>
### Observation Projection Rule
- Japanese: [射影規則](./NRA-IDE_Dictionary_JP.md#^observation-projection-rule) ^observation-projection-rule
- Symbol / fixed name: $\sigma$ / `observation_projection_rule`
- Type: map (fixed before evaluation)
- Meaning: the rule that maps an observation to the deviation measured from the reference state in the declared rupture direction; $\delta_n=\sigma(o_n)$ . Source: FORMULA §0.5.2
- Confusion notes: distinct from the projection $\Pi$ of SANDWICH_ARCH (2026-09-29)
- Related: [Projection](#^projection)

<a id="observation-value"></a>
### Observation Value
- Japanese: [観測値](./NRA-IDE_Dictionary_JP.md#^observation-value) ^observation-value
- Symbol / fixed name: $o_n$ / `observation_value`
- Type: Cause-Side input
- Meaning: a Cause-Side observation (may be multivariate), mapped to accumulated deviation by the projection rule. Source: FORMULA §0.5.2
- Confusion notes: formerly written $x_n$ , the same glyph as the computational state $x$ in FORMULA §5 (2026-09-29)
- Related: [Observation Projection Rule](#^observation-projection-rule)

<a id="other-target"></a>
### Other Target
- Japanese: [他構造](./NRA-IDE_Dictionary_JP.md#^other-target) ^other-target
- Symbol / fixed name: $(i)$ / `other_target_index`
- Meaning: another structure, or a substructure, that affects this one. Its observed physical state enters this structure as an observation event. Its evaluation outputs may be used here for recording in audit and structural testimony, as safe-side gauge inputs, and as pre-fixed physical-control commands; they do not enter this structure's target state
- Related: [Subject Target](#^subject-target)

<a id="out-of-domain"></a>
### Out of Domain
- Japanese: [定義域外](./NRA-IDE_Dictionary_JP.md#^out-of-domain) ^out-of-domain
- Symbol / fixed name: $\emptyset$ / `OUT_OF_DESCRIPTION_DOMAIN` (output `status`)
- Meaning: the case $\tau=0$ ; $R$ cannot be defined. Source: AXIOMS §1, §6, §10.7
- Notation: in this repository $\emptyset$ means "out of domain". It is not used for the empty set; write "empty" in words
- Prohibited uses: replacing $R$ with infinity; reinterpretation as RUPTURE_BOUNDARY
- Confusion notes: with discrete updates, if $\lambda$ reaches 1 in one step, the classification is out of domain even when the previous $R$ was below 1 (2026-09-28)
- Related: [Complete Rupture Boundary](#^complete-rupture-boundary)

<a id="phenomenon"></a>
### Phenomenon
- Japanese: [現象](./NRA-IDE_Dictionary_JP.md#^phenomenon) ^phenomenon
- Type: distinction of terms (a manifestation in an observable form)
- Meaning: the appearance or working in which what is real shows itself in an observable form. The emphasis is on being manifest and observable. It is not necessarily contained in an event (rainbow, superconductivity, social phenomenon); conversely, some real events do not appear in an observable form. Event and phenomenon are not in an inclusion relation but are overlapping, different views (attending to the occurrence, or to the observable appearance). It is the source of a numeric cut, but it cannot always be cut as a number. Source: the canon has no definition; this dictionary's organization of terms (provided by the user, 2026-11-12). "Physical phenomenon" and "the Cause-Side physical model that describes the phenomenon" in AXIOMS §15 match this use
- Notation: use [Event](#^event) when an occurrence is cut out as an object of analysis, and phenomenon when speaking of an observable appearance. Examples: confirm the fact that an earthquake occurred; compute the energy of the earthquake as a physical event; explain the mechanism of the earthquake as a natural phenomenon
- Confusion notes: event and phenomenon were not distinguished in the first draft of the judgment path / three-part set (2026-11-12 19:04) (2026-11-12). The first plan of the second draft placed phenomenon below event, but a phenomenon is not contained in an event. Changed to a set diagram (2026-11-13)
- Reading risk [Confirmed]: the translation is "phenomenon" (confirmed by the user, 2026-11-12)
- Related: [Event](#^event), [Reality](#^reality), [Observation Value](#^observation-value)

<a id="handoff-threshold"></a>
### Pre-Boundary Human Handoff Point
- Japanese: [境界前人間委譲点](./NRA-IDE_Dictionary_JP.md#^handoff-threshold) ^handoff-threshold
- Symbol / fixed name: $R_{\mathrm{handoff}}$ / `r_handoff` (output `thresholds.R_handoff`)
- Type: gauge (threshold)
- Meaning: the point at which autonomous new judgment and operation stop and are handed to an external human. Only execution authority moves. Source: AXIOMS §1, §9, §10.3
- Notation: the old names `R_op`, `Rop`, `rop`, `r_op` are compatibility inputs only and are not used in new documents
- Reading risk [Unconfirmed]: do not read "handoff" as transferring responsibility. Responsibility, legal liability, and knowledge do not move (AXIOMS §10.3)
- Related: [Boundary Warning Point](#^warning-threshold)

<a id="projection"></a>
### Projection
- Japanese: [射影](./NRA-IDE_Dictionary_JP.md#^projection) ^projection
- Symbol: $\Pi$
- Meaning: the operation that selects only Effect-Side content permitted by the current boundary state. Not an invertible map. Source: SANDWICH_ARCH §8.2
- Related: [Inverse Projection](#^inverse-projection), [Observation Projection Rule](#^observation-projection-rule)

<a id="reality"></a>
### Reality
- Japanese: [実在](./NRA-IDE_Dictionary_JP.md#^reality) ^reality
- Type: distinction of terms (a narrow range within [Existence](#^existence))
- Meaning: being physically and objectively genuine; the state of being there or not being there. It is narrower than [Existence](#^existence); there is existence other than reality (numbers, formulas, averages, inferences, concepts). Source: the canon has no definition; this dictionary's organization of terms (provided by the user, 2026-11-12)
- Notation: the English is "reality" and corresponds to 実在. "Actuality" (a narrower specialist concept, 現実性 / 実際性) is not used. Use it to speak of what physically and genuinely happened or is there
- Confusion notes:
  - "Actuality" was nearly assigned as the English translation. Actuality is a different specialist concept, distinguished from reality, and is not a translation of 実在 (2026-11-12)
  - Treating existence other than reality (a number, an average, an inference) as a real event (2026-11-12)
  - Writing "存在するが実在しない" (exists but is not real). In everyday Japanese, 実在する is close to "actually exists," so it reads as a contradiction. Write "exists but is not a physical reality" or "existence other than reality" (2026-11-13)
- Reading risk:
  - [Confirmed] the translation is "reality" (confirmed by the user, 2026-11-12)
  - [Unconfirmed] English "reality" also covers the Japanese 現実, so using it in the sense of [Situation at Hand](#^situation-at-hand) conflicts
- Related: [Existence](#^existence), [Event](#^event), [Situation at Hand](#^situation-at-hand)

<a id="reference-state"></a>
### Reference State
- Japanese: [基準状態](./NRA-IDE_Dictionary_JP.md#^reference-state) ^reference-state
- Type: declaration
- Meaning: the origin from which accumulated deviation is measured. Fixed before evaluation and not reset during it; redeclaration only between evaluations. Source: AXIOMS §4
- Confusion notes: an earlier draft wrote $x_{\mathrm{ref}}$ , which could be confused with the reference state $x_{\mathrm{exact}}$ of FORMULA §5–§6; it is written in words without a symbol (2026-09-28)
- Related: [Accumulated Deviation](#^accumulated-deviation), [Straightening](#^straightening)

<a id="remaining-absorption-margin"></a>
### Remaining Absorption Margin
- Japanese: [残存吸収余白](./NRA-IDE_Dictionary_JP.md#^remaining-absorption-margin) ^remaining-absorption-margin
- Symbol / fixed name: $M_\tau=\tau-\delta$ / `remaining_absorption_margin` (old name `remaining_slack` is deprecated)
- Type / unit: derived output; $u$
- Meaning: the part of the thickness not yet entered by deviation. Source: AXIOMS §5; FORMULA §2
- Confusion notes:
  - do not confuse with the absorption thickness (total width) (2026-09-26)
  - it was also called 残存吸収余裕 (AXIOMS §5) and 残存構造余裕 / "remaining structural margin" (AXIOMS §10.5, Thesis, docs); the Japanese name was unified to 余白 (2026-09-30)
- Reading risk [Unconfirmed]: do not read "margin" as a profit margin or a safety factor
- Related: [Remaining Ratio Margin](#^remaining-ratio-margin)

<a id="remaining-ratio-margin"></a>
### Remaining Ratio Margin
- Japanese: [残存比率余白](./NRA-IDE_Dictionary_JP.md#^remaining-ratio-margin) ^remaining-ratio-margin
- Symbol / fixed name: $M_R=1-R$ / `remaining_ratio_margin`
- Type / unit: derived output; dimensionless
- Meaning: Source: AXIOMS §5; FORMULA §2. Do not use the ambiguous single name `remaining margin`
- Notation: "ratio" means a margin measured on the scale of the boundary approach ratio $R$ . Its value equals $M_\tau/\tau$ ( $M_R=1-R=(\tau-\delta)/\tau$ )
- Confusion notes: AXIOMS §5 called it "dimensionless boundary margin" (境界余裕). Because the Japanese 余裕 is also used to describe the total width $\tau$ (AXIOMS §3, §4), the quantity names were unified to 余白 (2026-09-30)

<a id="structural-element-removal"></a>
### Removal of a Structural Element
- Japanese: [構造要素の除去](./NRA-IDE_Dictionary_JP.md#^structural-element-removal) ^structural-element-removal
- Meaning: planned removal of an undamaged structural element. It is not degradation and is not counted in the degradation fraction; the thickness decreases. Returning a removed element is treated anew as addition. Source: AXIOMS §7
- Confusion notes: there was no classification for removing a healthy element (such as scaling in a server), so it could only be recorded as "broken" (2026-09-29)
- Related: [Addition of a Structural Element](#^structural-element-addition)

<a id="repair"></a>
### Repair → see [Addition of a Structural Element](#^structural-element-addition)
- Japanese: [補修](./NRA-IDE_Dictionary_JP.md#^repair) ^repair
- May be used as an everyday word. In formulas it is treated as the addition of an element (the repair material); the degradation of existing elements does not decrease
- Confusion notes: the notation subtracting a "repair recovery" $\eta$ from the degradation fraction was abolished (2026-09-29)

<a id="replenishment"></a>
### Replenishment → see [Addition of a Structural Element](#^structural-element-addition)
- Japanese: [補充](./NRA-IDE_Dictionary_JP.md#^replenishment) ^replenishment
- Not a canonical term. "External replenishment", "exogenous replenishment", and "exogenous replenishment operation" up to AXIOMS v2.2 were changed to "addition of a structural element" in v2.3
- Confusion notes: it can be read as existing thickness returning (2026-09-29)

<a id="residual"></a>
### Residual
- Japanese: [残差](./NRA-IDE_Dictionary_JP.md#^residual) ^residual
- Symbol / fixed name: $\xi=x_{\mathrm{exact}}-x$ / (a variable of the complementary formula; no fixed name is defined)
- Type: a variable of the complementary formula. It has the same dimension as the state ( $[\xi]=X$ )
- Meaning: the difference between the current computational state $x$ and the predefined high-precision reference state $x_{\mathrm{exact}}$ . The input of the complementary formula (hybrid complement); it enters the second-order residual gate $G(\xi)=\xi\,\lvert\xi\rvert/(k+\lvert\xi\rvert)$ . Defined in FORMULA §5
- Permitted uses: auxiliary computation of the complementary formula (adopted and validated per domain)
- Prohibited uses: lightening, overturning, or replacing the judgment of the boundary approach ratio $R$ . An auxiliary term does not lower $R$, does not replace the state, and does not release the latch (AXIOMS §4.5)
- How to write: $x_{\mathrm{exact}}$ is a reference state with recorded provenance and uncertainty; it does not mean absolute ground truth
- Confusion notes:
  - it was formerly written $r$; it differed from $R$ only by case, so it was renamed $\xi$ (2026-09-30)
  - distinct from "残渣." They are read the same (ざんさ), but 残渣 is a physical leftover and 残差 is a numerical difference (2026-10-23). The April quantum-architecture "残渣" $r_t$ is a difference in meaning, and the glossary writes it "遅延参照残差" (delayed-reference residual); its former name was "残渣"
  - also distinct from [Residual Deviation](#^residual-deviation) $p_n$ (the part of the accumulated deviation that remains even after removing the action)
  - a function of the same form as $G$ is also applied to the delayed-reference residual (the difference from one's own past position). The residual $\xi$ serves the precision complement of a computation, and the delayed-reference residual serves damping and stabilization of a real machine; their uses differ (2026-11-20)
- Related: [Reference State](#^reference-state), [Residual Deviation](#^residual-deviation)

<a id="residual-deviation"></a>
### Residual Deviation
- Japanese: [残留ズレ](./NRA-IDE_Dictionary_JP.md#^residual-deviation) ^residual-deviation
- Symbol / fixed name: $p_n$ / `residual_deviation`
- Type: target state
- Meaning: the part of accumulated deviation that remains after the action is removed (the irreversible component). It does not decrease during an evaluation. Source: AXIOMS §4, §7; FORMULA §0.5.3
- Notation: with backward differences, $p_n=p_{n-1}+\Delta p_n$ and $p_n=p_0+\sum_{m=1}^{n}\Delta p_m$
- Confusion notes: residualDebt and $D_{\mathrm{long}}$ in the demos are quantities built from $R$ , not residual deviation (2026-09-29)
- Related: [Reversible Deviation](#^reversible-deviation), [Straightening](#^straightening)

<a id="residual-ratio-part"></a>
### Residual Part of the Ratio
- Japanese: [残留接近分](./NRA-IDE_Dictionary_JP.md#^residual-ratio-part) ^residual-ratio-part
- Symbol / fixed name: $R_{\mathrm{res},n}=p_n/\tau_n$
- Type: term arrangement outside the canon (dimensionless)
- Meaning: the part of the boundary-approach ratio $R_n$ due to residual deviation $p_n$: the approach that remains even if all action is removed now. $R_n\ge R_{\mathrm{res},n}$. Since $p_n$ does not decrease and $\tau_n$ does not increase unless a structural element is added, it does not decrease unless one is added. Source: no definition in the canon; this dictionary's term arrangement (draft). It does not redefine $R$ and does not classify canonical states
- Notation: Eq. 4 of the draft
- Confusion notes: it is not the [Residual Deviation](#^residual-deviation) $p_n$ itself (unit $u$) but a ratio. It is not [Residual](#^residual) $\xi$ (2026-11-16)
- Related: [Residual Deviation](#^residual-deviation), [Reversible Part of the Ratio](#^reversible-ratio-part), [Residual Penetration Term](#^residual-penetration-term)

<a id="residual-penetration-term"></a>
### Residual Penetration Term
- Japanese: [残留進入項](./NRA-IDE_Dictionary_JP.md#^residual-penetration-term) ^residual-penetration-term
- Symbol / fixed name: $\Delta p_n/\tau_n$
- Type: term arrangement outside the canon (dimensionless)
- Meaning: the part of the increment $R_n-R_{n-1}$ of the Primary Formula due to the increment $\Delta p_n\ge0$ of residual deviation. Its sign is non-negative. It is an increase that remains after the action is removed and cannot be undone during evaluation. Source: no definition in the canon; this dictionary's term arrangement (draft). \"Penetration term\" is a term of the note in FORMULA §4.7
- Notation: the second term of the increment decomposition (Eq. 3 of the draft). $\Delta p_n$ is divided by $\tau_n$
- Confusion notes: \"residual\" here means [Residual Deviation](#^residual-deviation) $p_n$. It is not [Residual](#^residual) $\xi$ (FORMULA §5) (2026-11-16)
- Reading risk [Unconfirmed]: \"residual\" is easily read as the Residual $\xi$. Here it is residual deviation
- Related: [Residual Deviation](#^residual-deviation), [Action Penetration Term](#^action-penetration-term), [Residual Part of the Ratio](#^residual-ratio-part)

<a id="restoration"></a>
### Restoration
- Japanese: [復元](./NRA-IDE_Dictionary_JP.md#^restoration) ^restoration
- Meaning: claiming a return to the initial structure. It requires evidence of both comparability and $\tau_{\mathrm{restored}}<\tau_0$ . Source: AXIOMS §8
- Confusion notes: "return of a value", "return of the physical state", and "sameness of history" are separate questions (derivation document, Proposition 2) (2026-09-29)
- Related: [Restored Absorption Thickness](#^restored-thickness)

<a id="restored-thickness"></a>
### Restored Absorption Thickness
- Japanese: [復元後の吸収厚み](./NRA-IDE_Dictionary_JP.md#^restored-thickness) ^restored-thickness
- Symbol: $\tau_{\mathrm{restored}}$
- Meaning: the thickness of the existing elements of the successor structure, excluding added elements, evaluated after an operation intended for restoration with the same subject, unit, and measurement rule. Source: AXIOMS §8
- Confusion notes: reading it as the whole thickness including added elements would violate $\tau_{\mathrm{restored}}<\tau_0$ for a reinforced bridge (2026-09-29)

<a id="reverse-derivation"></a>
### Reverse Derivation
- Japanese: [逆導出](./NRA-IDE_Dictionary_JP.md#^reverse-derivation) ^reverse-derivation
- Meaning: the following paths are reverse derivation and are prohibited, whether automatic, manual, human-reviewed, authorized, or versioned. Source: AXIOMS §14
  - Reverse derivation A (authority backflow): a path from Effect-Side to a Cause-Side value, threshold, state, irreversible latch, rule, transformation input, update ground, or provenance
  - Reverse derivation B (self-adjustment of the gauge): a path from an evaluation output (including moving averages and aggregates) to the reference, transformation rule, thresholds, or effective gate width of the same target
- Notation: judge by the origin and rewrite target of the path, not by symbol names. Give different names to things of different origin
- Confusion notes: the same symbol $R$ was used both for a stored evaluation output and for a ratio inside a physical law (2026-09-29). The word "reverse derivation" was used in at least nine senses (2026-09-27)
- Reading risk [Unconfirmed]: do not read "derivation" as a derivative or as a mathematical derivation of a result
- Related: [Evaluation Output](#^evaluation-output), [Evaluation Gauge](#^evaluation-gauge)

<a id="reverse-inference"></a>
### Reverse Inference
- Japanese: [逆推論](./NRA-IDE_Dictionary_JP.md#^reverse-inference) ^reverse-inference
- Meaning: estimating causes by similarity or association. Not an independent class of reverse derivation. Used as input to structural judgment it is reverse derivation A; uses outside structural judgment (such as creative writing) are outside the classification table. Source: SANDWICH_ARCH §8.4
- Confusion notes: in src/README, "Π⁻¹ (reverse inference)" and "Π⁻¹ (reverse derivation)" appear as two meanings of the same symbol (2026-09-28; note not yet reflected)
- Related: [Reverse Derivation](#^reverse-derivation)

<a id="reversible-deviation"></a>
### Reversible Deviation
- Japanese: [可逆成分](./NRA-IDE_Dictionary_JP.md#^reversible-deviation) ^reversible-deviation
- Symbol / fixed name: $q_n$ / `reversible_deviation`
- Type: target state
- Meaning: the part of accumulated deviation that returns toward the reference when the action is removed. Source: AXIOMS §4; FORMULA §0.5.3
- Notation: determined as $q_n=\sigma(o_n)-p_n$ (FORMULA §0.5.3; derivation document, P5)
- Confusion notes: an earlier draft called it "reversible penetration"; the canonical term is "reversible component" (2026-09-28)
- Reading risk [Unconfirmed]: do not read "reversible" as the thermodynamic reversible (quasi-static) process, nor as "if the value returns, the structure returns". The event history does not return (derivation document, Proposition 2b)
- Related: [Residual Deviation](#^residual-deviation), [Accumulated Deviation](#^accumulated-deviation)

<a id="reversible-ratio-part"></a>
### Reversible Part of the Ratio
- Japanese: [可逆接近分](./NRA-IDE_Dictionary_JP.md#^reversible-ratio-part) ^reversible-ratio-part
- Symbol / fixed name: $R_{\mathrm{rev},n}=q_n/\tau_n$
- Type: term arrangement outside the canon (dimensionless)
- Meaning: the part of the boundary-approach ratio $R_n$ due to the reversible component $q_n$. It returns toward 0 when the action is removed. $R_n=R_{\mathrm{rev},n}+R_{\mathrm{res},n}$. Source: no definition in the canon; this dictionary's term arrangement (draft). It does not redefine $R$ and does not classify canonical states (state classification is done by $R$ and the thresholds alone)
- Notation: Eq. 4 of the draft. $q_n$ has unit $u$; $R_{\mathrm{rev},n}$ is dimensionless
- Confusion notes: it is not the [Reversible Deviation](#^reversible-deviation) $q_n$ itself (unit $u$), but its ratio to $\tau_n$ (2026-11-16)
- Related: [Reversible Deviation](#^reversible-deviation), [Residual Part of the Ratio](#^residual-ratio-part), [Boundary-Approach Ratio](#^boundary-approach-ratio)

<a id="side-specific-gate-width"></a>
### Side-Specific Effective Gate Width
- Japanese: [側別有効ゲート幅](./NRA-IDE_Dictionary_JP.md#^side-specific-gate-width) ^side-specific-gate-width
- Symbol / fixed name: $\tau_{\mathrm{upper}}$ , $\tau_{\mathrm{lower}}$ / `tau_upper`, `tau_lower`
- Type: gauge (used only in the secondary formula)
- Meaning: may increase or decrease; does not mean spontaneous recovery of the underlying absorption thickness. Source: FORMULA §4.4
- Prohibited uses: feeding evaluation outputs ( $R$ family) into the shape-transformation functions
- Related: [Effective Thickness](#^effective-thickness)

<a id="situation-at-hand"></a>
### Situation at Hand
- Japanese: [現実](./NRA-IDE_Dictionary_JP.md#^situation-at-hand) ^situation-at-hand
- Type: distinction of terms (not used as a technical term; "Situation at Hand" is a gloss, and there is no fixed English term for 現実)
- Meaning: recognition of the situation in front of us, used in the context of accepting, judging, or planning. It is distinct from reality (being physically genuine). Source: the canon has no definition; this dictionary's organization of terms (provided by the user, 2026-11-12)
- Notation: do not write 現実の〜 for what physically and genuinely happened or is there; write 実在の〜 ([Reality](#^reality)) or "physical". General uses such as "practical constraints" are not excluded. No fixed English term is assigned, because "reality" is used for [Reality](#^reality)
- Confusion notes: in the first draft of the judgment path / three-part set (2026-11-12 19:04), 現実の〜 was used 48 times, mostly in the sense of reality, as in "現実の分離" and "現実の事象" (2026-11-12)
- Reading risk [Unconfirmed]: English "reality" covers both 現実 and 実在. Using "reality" for 現実 in English text conflicts with the translation of [Reality](#^reality)
- Related: [Reality](#^reality), [Fact](#^fact)

<a id="straightening"></a>
### Straightening
- Japanese: [矯正](./NRA-IDE_Dictionary_JP.md#^straightening) ^straightening
- Meaning: an operation that forces a stretch or bend back. Because it lowers the deviation measured from the fixed reference, it is not handled within an evaluation; the evaluation ends and is redeclared. Source: AXIOMS §7
- Confusion notes: the wording of AXIOMS v2.2, readable as "residual deviation may decrease with a repair event", was changed in v2.3 (2026-09-29)
- Related: [Residual Deviation](#^residual-deviation), [Reference State](#^reference-state)

<a id="structural-continuity"></a>
### Structural Continuity
- Japanese: [構造連続性](./NRA-IDE_Dictionary_JP.md#^structural-continuity) ^structural-continuity
- Symbol / fixed name: $\omega$ / `omega`
- Type: auxiliary structural quantity (Cause-Side)
- Meaning: indicates whether the structure continues its transition. $\omega>0$ only when continuity is confirmed under a continuous observation or phase-update rule that the domain fixed before evaluation. Source: AXIOMS §1 (notation), §4.5
- Origin: Cause-Side observation; transformation rules fixed before evaluation
- Prohibited uses: obtaining it from evaluation outputs ( $R$ , the canonical state, the irreversible latch, or their aggregates)
- Notation: its mapping to the sequence of evaluations is declared per evaluation as an optional element of the declaration (no general rule; derivation document P0)
- Confusion notes: do not write a missing observation as $\omega=0$ (AXIOMS §4.5). The docs Chapter 12 glossary called it "transition-continuation quantity" (2026-09-29)
- Related: [Transition Phase](#^transition-phase)

<a id="structural-element"></a>
### Structural Element
- Japanese: [構造要素](./NRA-IDE_Dictionary_JP.md#^structural-element) ^structural-element
- Symbol / fixed name: $e$ / `element_id`
- Type: index
- Meaning: an element constituting the evaluation target. $e=0$ is the structure at declaration; $e\ge1$ are added elements. Each has a declared thickness $\tau^{[e]}_0$ and a degradation fraction $\lambda^{[e]}_n$ . Source: FORMULA §0.5.4
- Related: [Active Elements](#^active-elements), [Addition of a Structural Element](#^structural-element-addition)

<a id="structural-sensitivity"></a>
### Structural Sensitivity
- Japanese: [構造感度](./NRA-IDE_Dictionary_JP.md#^structural-sensitivity) ^structural-sensitivity
- Symbol: $S=1/M_\tau$
- Type / unit: derived output; $u^{-1}$
- Meaning: the inverse of the remaining absorption margin. Source: FORMULA §3
- Confusion notes: do not write the entropy quantity $\mathrm{entropy}$ or `entropy_export` as $S$ (AXIOMS §4.5, FORMULA §7) (2026-09-29)
- Related: [Remaining Absorption Margin](#^remaining-absorption-margin), [Entropy Quantity](#^entropy-quantity)

<a id="structural-testimony"></a>
### Structural Testimony
- Japanese: [構造証言](./NRA-IDE_Dictionary_JP.md#^structural-testimony) ^structural-testimony
- Meaning: continuing to record and report the state of the structure in fixed fields and formats. It does not stop while $R<1.0$ ; at $R\ge1.0$ it switches to post-rupture fixed testimony. Source: AXIOMS §11
- Reading risk [Unconfirmed]: do not read "testimony" in its courtroom sense
- Related: [Event History](#^event-history)

<a id="subject-target"></a>
### Subject Target
- Japanese: [自構造](./NRA-IDE_Dictionary_JP.md#^subject-target) ^subject-target
- Symbol / fixed name: $(\mathrm{self})$ / `subject_target`
- Meaning: the structure being evaluated. Other structures are $(i)$
- Confusion notes: formerly written with the structure name $G$ (the same glyph as $G(r)$ in FORMULA §5). The proposed $k$ was not adopted because it collides with the knee value $k$ (2026-09-29)
- Related: [Other Target](#^other-target)

<a id="suppression-rule"></a>
### Suppression Rule
- Japanese: [抑止規則](./NRA-IDE_Dictionary_JP.md#^suppression-rule) ^suppression-rule
- Symbol / fixed name: $\mathsf{Suppress}_j$, $\mathsf{Suppress}^{(i)}_n$
- Type: term arrangement outside the canon (detailed rule; an element of the evaluation declaration)
- Meaning: a detailed rule that adds suppression to the canonical Fail-Closed. It is fixed in the [Evaluation Declaration](#^evaluation-declaration) $\mathsf{Decl}_j$ before evaluation. Autonomous processing is permitted only when the [Target Boundary State](#^target-state) is below the handoff point and this rule does not hold. Source: no definition in the canon; this dictionary's term arrangement (Eq. 5.3 of the extended-formula system)
- Permitted use: it may only add suppression. It must not lift or relax any state that the canon suppresses (one-way principle)
- Confusion notes: it is not a canonical state name. It is also distinct from Fail-Closed itself, which is an operational principle (2026-11-18)
- Related: [Evaluation Declaration](#^evaluation-declaration), [Target Boundary State](#^target-state)

<a id="target-state"></a>
### Target Boundary State
- Japanese: [状態区分](./NRA-IDE_Dictionary_JP.md#^target-state) ^target-state
- Symbol / fixed name: $\mathsf{State}_n$ / `target_state` (values: `PERMIT`, `BOUNDARY_WARNING`, `HANDOFF_REQUIRED`, `IRREVERSIBLE_TRANSITION`, `RUPTURE_BOUNDARY`)
- Type: canonical state
- Meaning: the state determined by a valid $R$ and the latch. Source: AXIOMS §9–§11.1
- Confusion notes: formerly written $Q_n$ , differing only by case from the reversible component $q_n$ (2026-09-29)
- Related: [Instantaneous Classification](#^instantaneous-classification), [Irreversible Latch](#^irreversible-latch)

<a id="target-physical-state"></a>
### Target Physical State
- Japanese: [対象状態](./NRA-IDE_Dictionary_JP.md#^target-physical-state) ^target-physical-state
- Symbol / fixed name: $\mathsf{Phys}^{(\mathrm{self})}_n$ / `target_physical_state`
- Type: state record
- Meaning: the target's physical state $(q_n,p_n,(\lambda^{[e]}_n)_{e\in\mathsf{Active}_n})$ . It excludes the evaluation state (latch) and the event history
- Origin: observed physical events; the target's physical laws
- Prohibited uses: reading back evaluation outputs (of this or another structure)
- Confusion notes:
  - only observed physical events enter the target state. Do not mix the physical state, the evaluation state, and the event history (2026-09-29)
  - it was formerly written $\mathcal{W}^{(\mathrm{self})}_n$; it differed from work $W$ of AXIOMS v2.4 only by decoration, so it was renamed (2026-09-29)
  - signs that appear before an irreversible transition were written only as "visualized" or "visible". Sounds, vibration, felt resistance, and instrument readings are also observable physical events. Write them as observable physical events (seen, heard, felt, or read on instruments) (2026-10-22). Use "visualization" only for output shown as a screen or figure (Effect-Side display)
- Related: [Evaluation State](#^evaluation-state), [Event History](#^event-history)

<a id="temporary-reversible-deviation"></a>
### Temporary Reversible Deviation
- Japanese: [一時的な可逆成分](./NRA-IDE_Dictionary_JP.md#^temporary-reversible-deviation) ^temporary-reversible-deviation
- Symbol / fixed name: $q^{\mathrm{temp}}_n$ / `temporary_reversible_deviation`
- Type: target state (part of the reversible component $q_n$ )
- Meaning: a receiving width temporarily narrowed by an action or condition, counted on the deviation side. It returns to 0 when the condition is removed. Source: AXIOMS §7 interpretive-boundary comment (a temporary thickness reduction is counted as the reversible component); FORMULA §0.5.3
- Notation: not subtracted from the effective thickness; counted by $\mathsf{Alloc}$ as action and included in $q_n$
- Confusion notes: it had been called "temporary thickness reduction" (symbol $\mu_n$ ). Although named as a thickness, it is counted on the deviation side, so it was renamed (2026-09-29)
- Reading risk [Unconfirmed]: do not read "reversible" as the thermodynamic reversible process. Here it means "returns when the condition is removed"
- Related: [Reversible Deviation](#^reversible-deviation), [Effective Thickness](#^effective-thickness)

<a id="thickness-composition-rule"></a>
### Thickness Composition Rule
- Japanese: [合成規則](./NRA-IDE_Dictionary_JP.md#^thickness-composition-rule) ^thickness-composition-rule
- Symbol / fixed name: $\mathrm{Comp}_\tau$ / `thickness_composition_rule`
- Type: map (fixed before evaluation)
- Meaning: the rule that determines the effective thickness of the whole from element thicknesses; $\tau_n=\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_n}\bigr)$ . Conditions: non-decreasing in each argument; finite, non-negative, and keeping the unit; equal to the element's thickness for a single element; zero when all elements are zero; and, where removal is allowed within an evaluation, not increasing when an element is removed. Source: FORMULA §0.5.4
- Notation: a sum for parallel elements. For series ( $\min$ ), removing an element can make the whole stronger, so removal is not handled within the evaluation and is treated as a declaration change
- Confusion notes: formerly written $\Gamma$ , differing only by case from the damping coefficient $\gamma$ of FORMULA §5 (2026-09-29). While adding conditions, it was found that imposing "removal does not increase the value" on every form makes series structures unrepresentable (2026-09-29)
- Related: [Active Elements](#^active-elements), [Addition of a Structural Element](#^structural-element-addition)

<a id="threshold-margin"></a>
### Threshold Margin
- Japanese: [閾値余白](./NRA-IDE_Dictionary_JP.md#^threshold-margin) ^threshold-margin
- Symbol / fixed name: $m_{\theta,n}=\theta\,\tau_n-\delta_n$
- Type: term arrangement outside the canon (unit $u$)
- Meaning: the amount by which $\delta$ can still increase before the threshold $\theta$ (any of $R_{\mathrm{warn}}$, $R_{\mathrm{handoff}}$, $R_{\mathrm{irrev}}$, $1.0$) is reached. $m_{\theta,n}\le0$ means that threshold has already been reached. At the next update, $R_{n+1}\ge\theta$ is equivalent to $m_{\theta,n}\le\Delta\delta_{n+1}-\theta\,\Delta\tau_{n+1}$ (for $\tau_{n+1}>0$). Source: no definition in the canon; this dictionary's term arrangement (draft)
- Notation: Eqs. 5a and 5b of the draft. At $\theta=1$, $m_{1,n}=\tau_n-\delta_n=M_\tau$
- Confusion notes:
  - The [Remaining Absorption Margin](#^remaining-absorption-margin) $M_\tau$ is the case $\theta=1$ (the complete-rupture boundary) only. Other thresholds give other values (2026-11-16)
  - The [Remaining Ratio Margin](#^remaining-ratio-margin) $M_R=1-R$ is dimensionless and is not multiplied by $\tau$ (2026-11-16)
  - $\theta$ is the general symbol for a threshold. It is distinct from the dimension symbol $\mathsf{\Theta}$ (thermodynamic temperature) (2026-11-16)
- Related: [Remaining Absorption Margin](#^remaining-absorption-margin), [Remaining Ratio Margin](#^remaining-ratio-margin), [Boundary Warning Point](#^warning-threshold), [Pre-Boundary Human Handoff Point](#^handoff-threshold)

<a id="transition-phase"></a>
### Transition Phase
- Japanese: [遷移位相](./NRA-IDE_Dictionary_JP.md#^transition-phase) ^transition-phase
- Symbol / fixed name: $\mathrm{Phase}$ / `transition_phase`
- Type: auxiliary structural quantity (Cause-Side; internal state)
- Meaning: an internal state showing which stage of transition the target structure occupies, updated under a Cause-Side-derived transition rule. Source: AXIOMS §4.5
- Origin: Cause-Side observation; transformation rules fixed before evaluation
- Prohibited uses: reading it as a spatial coordinate or a model-generated embedding; obtaining it from evaluation outputs
- Notation: spelled $\mathrm{Phase}$ ; $\varphi$ and $\phi$ are not used
- Confusion notes: the draft wrote $\varphi$ , which would differ from the auxiliary computation term $\Phi(x)$ of FORMULA §5.1 only by case, so it was renamed (2026-09-29)
- Reading risk [Unconfirmed]: English phase is easily read as a phase of matter or the phase of a wave. Here it is a stage of transition
- Related: [Structural Continuity](#^structural-continuity)

<a id="work-quantity"></a>
### Work
- Japanese: [仕事量](./NRA-IDE_Dictionary_JP.md#^work-quantity) ^work-quantity
- Symbol / fixed name: $W$ / `work_quantity`
- Type: auxiliary structural quantity (optional; Cause-Side)
- Meaning: an optional quantity used only when a domain fixes its definition, unit, and observation method. Source: AXIOMS §4.5. Not included in the reserved list of FORMULA §7
- Origin: Cause-Side observation; transformation rules fixed before evaluation
- Prohibited uses: obtaining it from evaluation outputs ( $R$ , the canonical state, the irreversible latch, or their aggregates)
- Confusion notes: it differed from the former symbol $\mathcal{W}$ of the target physical state only by decoration; the target-state side was renamed to $\mathsf{Phys}$ (2026-09-29)
- Reading risk [Unconfirmed]: easily read directly as mechanical work (force × displacement). The definition is given by the domain
- Related: [Target Physical State](#^target-physical-state)

---

## 2. Symbols

### 2.1 Latin letters

| Symbol | Entry |
|---|---|
| $a_n$ | [Applied Action](#^applied-action) |
| $\mathsf{Active}_n$ | [Active Elements](#^active-elements) |
| $C$ , $C_n$ | [Constraint](#^external-constraint) |
| $\mathrm{Class}(R)$ | [Instantaneous Classification](#^instantaneous-classification) |
| $\mathrm{Comp}_\tau$ | [Thickness Composition Rule](#^thickness-composition-rule) |
| $\mathrm{ctx}_n$ | context, authority, and provenance ([Event Allocation Rule](#^event-allocation-rule)) |
| $D$ | [Dominant Side](#^dominant-side) |
| $\mathsf{Decl}$ | [Evaluation Declaration](#^evaluation-declaration) |
| $e$ | [Structural Element](#^structural-element) |
| $\mathrm{entropy}$ | [Entropy Quantity](#^entropy-quantity) |
| $\mathrm{Ev}_n$ | [Observation Event](#^observation-event) |
| $\mathrm{EvalGraph}^{(j)}$ | expanded evaluation graph (derivation document, Part 3) |
| $g_p$ , $g^{[e]}_\lambda$ | increment laws of residual deviation and element degradation (physical laws; they do not take evaluation outputs as input) |
| $\mathsf{Gauge}^{(\mathrm{self})}$ | [Evaluation Gauge](#^evaluation-gauge) |
| $\mathsf{History}_n$ | [Event History](#^event-history) |
| $M_R$ , $M_\tau$ | [Remaining Ratio Margin](#^remaining-ratio-margin), [Remaining Absorption Margin](#^remaining-absorption-margin) |
| $m_{\theta,n}$ | [Threshold Margin](#^threshold-margin) |
| $o_n$ | [Observation Value](#^observation-value) |
| $\mathsf{Out}^{(\mathrm{self})}_n$ | [Evaluation Output](#^evaluation-output) |
| $p_n$ | [Residual Deviation](#^residual-deviation) |
| $\mathrm{Phase}$ | [Transition Phase](#^transition-phase) |
| $\mathsf{Phys}^{(\mathrm{self})}_n$ | [Target Physical State](#^target-physical-state) |
| $q_n$ , $q^{\mathrm{temp}}_n$ | [Reversible Deviation](#^reversible-deviation), [Temporary Reversible Deviation](#^temporary-reversible-deviation) |
| $R$ , $R_{\mathrm{target}}$ | [Boundary Approach Ratio](#^boundary-approach-ratio) |
| $R_{\mathrm{rev},n}$ , $R_{\mathrm{res},n}$ | [Reversible Part of the Ratio](#^reversible-ratio-part), [Residual Part of the Ratio](#^residual-ratio-part) (term arrangement of the draft; does not redefine $R$) |
| $R_{\mathrm{warn}}$ , $R_{\mathrm{handoff}}$ , $R_{\mathrm{irrev}}$ | [Warning Point](#^warning-threshold), [Handoff Point](#^handoff-threshold), [Irreversible Transition Onset](#^irreversible-threshold) |
| $R_{\mathrm{upper}}$ , $R_{\mathrm{lower}}$ , $R_{\mathrm{dir}}$ | side-specific ratios and directional aggregate (auxiliary; not canonical $R$ ; FORMULA §4.5, §4.6) |
| $S$ | [Structural Sensitivity](#^structural-sensitivity) |
| $\mathsf{State}_n$ | [Target Boundary State](#^target-state) |
| $u$ | the unit shared by $\delta$ and $\tau$ |
| $\mathsf{Update}$ | update rule (derivation document, Part 3) |
| $W$ | [Work](#^work-quantity) |
| $Z_n$ | [Decision-Sufficient State](#^decision-sufficient-state) |

### 2.2 Greek letters

| Symbol | Entry |
|---|---|
| $\alpha_u$ , $\alpha_l$ | smoothing coefficients (FORMULA §4.2; fixed names `alpha_upper`, `alpha_lower`) |
| $\gamma$ | damping coefficient (FORMULA §5) |
| $\delta$ , $\delta_{\mathrm{upper}}$ , $\delta_{\mathrm{lower}}$ | [Accumulated Deviation](#^accumulated-deviation) (side-specific: FORMULA §4.1) |
| $\Delta\tau^{\mathrm{deg}}_n$ , $\Delta\tau^{\mathrm{comp}}_n$ | [Degradation Contraction Term](#^degradation-contraction-term), [Composition Term](#^composition-term) (the two-way split of the change of thickness; superscripts are labels, set upright) |
| $\epsilon$ | minimum threshold / near-zero (AXIOMS §1) |
| $\theta$ | the general symbol for the threshold of the [Threshold Margin](#^threshold-margin) (any of $R_{\mathrm{warn}}$, $R_{\mathrm{handoff}}$, $R_{\mathrm{irrev}}$, $1.0$). Distinct from the dimension symbol $\mathsf{\Theta}$ |
| $\ell_n$ | [Irreversible Latch](#^irreversible-latch) |
| $\lambda^{[e]}_n$ , $\lambda_n$ | [Degradation Fraction](#^degradation-fraction) |
| $\xi$ | residual (FORMULA §5; formerly $r$ ) |
| $\Pi$ , $\Pi^{-1}$ | [Projection](#^projection), [Inverse Projection](#^inverse-projection) |
| $\rho$ | reversible response (derivation document, Part 3) |
| $\sigma$ | [Observation Projection Rule](#^observation-projection-rule) |
| $\tau$ , $\tau_n$ , $\tau_0$ , $\tau^{[e]}_0$ , $\tau_{\mathrm{restored}}$ | [Absorption Thickness](#^absorption-thickness), [Effective Thickness](#^effective-thickness), [Declared Thickness](#^declared-thickness), [Restored Absorption Thickness](#^restored-thickness) |
| $\tau_{\mathrm{upper}}$ , $\tau_{\mathrm{lower}}$ | [Side-Specific Effective Gate Width](#^side-specific-gate-width) |
| $\Phi(x)$ | auxiliary computation term (FORMULA §5.1); distinct from the transition phase $\mathrm{Phase}$ |
| $\omega$ | [Structural Continuity](#^structural-continuity) |

### 2.3 Decorated letters

There are currently no decorated-letter symbols. $\mathcal{C}_n$ , $\mathcal{W}^{(\mathrm{self})}_n$ , $\mathcal{K}^{(\mathrm{self})}$ , and $\mathcal{Y}^{(\mathrm{self})}_n$ were renamed on 2026-09-29 to $\mathsf{Active}_n$ , $\mathsf{Phys}^{(\mathrm{self})}_n$ , $\mathsf{Gauge}^{(\mathrm{self})}$ , and $\mathsf{Out}^{(\mathrm{self})}_n$ , and moved to 2.1.

### 2.4 Operators and relations (outside the rule)

| Display | Meaning | Note |
|---|---|---|
| $\sum$ | sum | state the index range |
| $\Delta$ | difference / increment | write **backward differences**: $\Delta x_n=x_n-x_{n-1}$ (FORMULA §4.7). The derivation document was aligned to backward differences on 2026-09-29 |
| $\mathrm{d}/\mathrm{d}t$ , $\partial$ | derivative, partial derivative | upright is recommended for new writing (0.5); the italic in FORMULA §4.7 and AXIOMS §5 is also accepted |
| $\int$ , $\lim$ | integral, limit | — |
| $\to$ | depends on context: limit, direction of a map, an edge of a computation path | as a path edge: "which quantity is computed from which" |
| $\leadsto$ | a path exists (reaches after some steps) | — |
| $\Rightarrow$ , $\not\Rightarrow$ , $\iff$ | implies, does not necessarily imply, if and only if | — |
| $\land$ , $\lor$ | and, or | $\lor$ in the latch formula is logical OR |
| $\in$ , $\subseteq$ , $\cup$ , $\exists$ | belongs to, subset, union, exists | — |
| $\emptyset$ | **out of domain** (AXIOMS §1) | not used for the empty set |
| $\max$ , $\min$ , $\arg\max$ | maximum, minimum, argument of the maximum | — |
| $\lvert x\rvert$ | absolute value | not used for the number of records (→ $\#$ ) |
| $\#$ | number of records | $\#\mathsf{History}_n$ |
| $\mathbf{1}\{\cdot\}$ | indicator function (1 if true, 0 if false) | — |
| $\approx$ , $\sim$ , $\ll$ , $\gg$ | approximately, asymptotically equal, much smaller / larger | — |
| $\oplus$ | **appending to the end of a record sequence** | not addition, direct sum, or exclusive OR |
| $\mathbb{R}$ , $\mathbb{R}_{\mathrm{finite}}$ | real numbers, finite real numbers | — |
| $\boxed{\ }$ | the concluding formula of the section | — |
| ∎ | end of proof | — |

### 2.5 Dimension symbols (outside the rule)

| Display | Meaning | Note |
|---|---|---|
| $[x]$ | the dimension of quantity $x$ | — |
| $\mathsf{L}$ , $\mathsf{M}$ , $\mathsf{T}$ , $\mathsf{I}$ , $\mathsf{\Theta}$ , $\mathsf{N}$ , $\mathsf{J}$ | ISQ base dimensions | upright sans-serif capitals (0.5) |
| $X$ , $T$ (FORMULA §5.2) | dimension of state, dimension of time | italic is accepted as the notation of this repository (0.5) |
| $[R]=1$ | dimensionless | — |

---

## 3. Fixed names (alphabetical)

| Fixed name | Entry |
|---|---|
| `active_elements` | [Active Elements](#^active-elements) |
| `alpha_upper`, `alpha_lower` | smoothing coefficients (2.2) |
| `applied_action` | [Applied Action](#^applied-action) |
| `audit_log` | deprecated combined view; canonical are `structural_disclosure_log` and `input_exception_log` |
| `CONFESSION` | [Confession](#^confession) |
| `d_delta_dt`, `d_tau_dt` | rates of change of deviation and thickness ([Double Fluctuation](#^double-fluctuation); FORMULA §4.7) |
| `decision_sufficient_state` | [Decision-Sufficient State](#^decision-sufficient-state) |
| `declared_target` | declared target (FORMULA §0) |
| `delta`, `observed_delta` | [Accumulated Deviation](#^accumulated-deviation) |
| `delta_upper`, `delta_lower` (arguments `current_delta_upper`, `current_delta_lower`) | side-specific accumulated deviation (FORMULA §4.1) |
| `dominant_side` | [Dominant Side](#^dominant-side) |
| `element_declared_tau` | element declared thickness ([Structural Element](#^structural-element)) |
| `element_degradation_fraction` | [Degradation Fraction](#^degradation-fraction) |
| `element_id` | [Structural Element](#^structural-element) |
| `entropy_export` | remainder not carried forward in a discrete transition (see the notation of [Entropy Quantity](#^entropy-quantity)) |
| `entropy_quantity` | [Entropy Quantity](#^entropy-quantity) |
| `evaluation_archive` | [Evaluation Archive](#^evaluation-archive) |
| `evaluation_declaration` | [Evaluation Declaration](#^evaluation-declaration) |
| `evaluation_gauge` | [Evaluation Gauge](#^evaluation-gauge) |
| `evaluation_output` | [Evaluation Output](#^evaluation-output) |
| `event_allocation_rule` | [Event Allocation Rule](#^event-allocation-rule) |
| `event_history` | [Event History](#^event-history) |
| `external_constraint` | [Constraint](#^external-constraint) |
| `initial_tau` | [Declared Thickness](#^declared-thickness) |
| `instantaneous_classification` | [Instantaneous Classification](#^instantaneous-classification) |
| `irreversible_latched` | [Irreversible Latch](#^irreversible-latch) |
| `NOT_OBSERVABLE` | [Not Observable](#^not-observable) |
| `observation_event` | [Observation Event](#^observation-event) |
| `observation_projection_rule` | [Observation Projection Rule](#^observation-projection-rule) |
| `observation_value` | [Observation Value](#^observation-value) |
| `omega` | [Structural Continuity](#^structural-continuity) |
| `other_target_index` | [Other Target](#^other-target) |
| `OUT_OF_DESCRIPTION_DOMAIN` | [Out of Domain](#^out-of-domain) |
| `R`, `R_upper`, `R_lower`, `R_dir` | [Boundary Approach Ratio](#^boundary-approach-ratio); side-specific ratios |
| `r_warn`, `r_handoff`, `r_irrev` (outputs `thresholds.R_warn`, etc.) | thresholds |
| `R_op`, `Rop`, `rop`, `r_op` | compatibility inputs (→ `R_handoff`, `r_handoff`); not used in new documents |
| `remaining_absorption_margin` (old `remaining_slack`) | [Remaining Absorption Margin](#^remaining-absorption-margin) |
| `remaining_ratio_margin` | [Remaining Ratio Margin](#^remaining-ratio-margin) |
| `residual_deviation` | [Residual Deviation](#^residual-deviation) |
| `reversible_deviation` | [Reversible Deviation](#^reversible-deviation) |
| `subject_target` | [Subject Target](#^subject-target) |
| `target_physical_state` | [Target Physical State](#^target-physical-state) |
| `target_state` | [Target Boundary State](#^target-state) |
| `tau`, `observed_tau` | [Absorption Thickness](#^absorption-thickness) |
| `tau_upper`, `tau_lower` | [Side-Specific Effective Gate Width](#^side-specific-gate-width) |
| `temporary_reversible_deviation` | [Temporary Reversible Deviation](#^temporary-reversible-deviation) |
| `thickness_composition_rule` | [Thickness Composition Rule](#^thickness-composition-rule) |
| `transition_phase` | [Transition Phase](#^transition-phase) |
| `work_quantity` | [Work](#^work-quantity) |

---

## 4. Index and label conventions

### 4.1 Subscripts and superscripts

| Display | Meaning |
|---|---|
| $_n$ | update index; event $\mathrm{Ev}_n$ advances the state from $n-1$ to $n$ (not a time) |
| $_t$ | time (FORMULA, AXIOMS) |
| $_0$ | start of evaluation / before transition |
| $^{[e]}$ | structural element $e$ |
| $^{(\mathrm{self})}$ , $^{(i)}$ | this structure, another structure $i$ |
| $^{(j)}$ | evaluation index $j$ |
| $^{(-)}$ , $^{(+)}$ | before and after a single event |
| $_{\mathrm{upper}}$ , $_{\mathrm{lower}}$ | upper side, lower side (secondary formula) |
| $_{\mathrm{warn}}$ , $_{\mathrm{handoff}}$ , $_{\mathrm{irrev}}$ | kinds of threshold |
| $^{\mathrm{temp}}$ | temporary |
| $_{\mathrm{low}}$ , $_{\mathrm{high}}$ | two compared objects (derivation document, Proposition 4) |

### 4.2 Labels (outside the rule)

| Label | Meaning | Note |
|---|---|---|
| P0–P9 | premises of the derivation document | — |
| (i)–(vi) | conditions of P9 and Part 3 (Roman numerals) | distinct from the other-structure index $i$ |
| 【1】–【11】 | sections of Part 1 of the derivation document | — |
| Stages 1–7 | stages of the derivation chain | — |
| Lemmas 1–3, Propositions 0–6 (including 2a, 2b) | lemmas and propositions of the derivation document | — |
| LC-1–LC-4 | link conditions | formerly C1–C4 |
| §n | section of a document | — |
| Reverse derivation A, B | classes of reverse derivation | — |
| Upper-case English (PERMIT, etc.) | names of canonical states and classifications | — |
| "A", "B" in tables | names of compared objects | not symbols |

---

## 5. Confusion log (by date)

The content is in the "Confusion notes" of each entry. This section is a chronological guide.

| Date | What was confused with what | Entry |
|---|---|---|
| 2026-09-26 | absorption thickness (total width) and the remainder (margin) | [Absorption Thickness](#^absorption-thickness), [Remaining Absorption Margin](#^remaining-absorption-margin) |
| 2026-09-27 | "reverse derivation" used in at least nine senses | [Reverse Derivation](#^reverse-derivation) |
| 2026-09-27 | a directional instruction taken as permission to write the canon (working procedure) | process record, Section 4 |
| 2026-09-28 | whether accumulated deviation can decrease (contains a reversible component) was not in the canon | [Accumulated Deviation](#^accumulated-deviation) |
| 2026-09-28 | "reversible penetration" and the canonical "reversible component" | [Reversible Deviation](#^reversible-deviation) |
| 2026-09-28 | reference state $x_{\mathrm{ref}}$ and reference state $x_{\mathrm{exact}}$ | [Reference State](#^reference-state) |
| 2026-09-28 | not observable and CONFESSION (errors in both directions) | [Not Observable](#^not-observable) |
| 2026-09-28 | Π⁻¹ (reverse inference) and Π⁻¹ (reverse derivation) | [Reverse Inference](#^reverse-inference) |
| 2026-09-29 | replenishment, repair, restoration, and the addition of a structural element | [Addition of a Structural Element](#^structural-element-addition), [Replenishment](#^replenishment), [Repair](#^repair) |
| 2026-09-29 | remeasurement / structural change and the next evaluation snapshot | [Evaluation Snapshot](#^evaluation-snapshot) |
| 2026-09-29 | straightening and repair (does residual deviation decrease?) | [Straightening](#^straightening) |
| 2026-09-29 | removing a healthy element and rupture | [Removal of a Structural Element](#^structural-element-removal) |
| 2026-09-29 | a temporarily narrowed width and a decrease of effective thickness | [Temporary Reversible Deviation](#^temporary-reversible-deviation) |
| 2026-09-29 | $\tau_{\mathrm{restored}}$ and the whole thickness including added elements | [Restored Absorption Thickness](#^restored-thickness) |
| 2026-09-29 | another structure's evaluation output and an observed physical event | [Boundary Approach Ratio](#^boundary-approach-ratio), [Other Target](#^other-target) |
| 2026-09-29 | a stored evaluation output $R$ and a ratio inside a physical law | [Reverse Derivation](#^reverse-derivation) |
| 2026-09-29 | physical state, evaluation state, and event history | [Target Physical State](#^target-physical-state), [Event History](#^event-history) |
| 2026-09-29 | single-element $\tau_0$ , $\lambda_n$ and the general multi-element form | [Degradation Fraction](#^degradation-fraction), [Declared Thickness](#^declared-thickness) |
| 2026-09-29 | distinctions only by typeface or case ( $\mathcal{D}$ and $D$ , $\Gamma$ and $\gamma$ , $\Lambda$ and $\lambda$ , $Q$ and $q$ , $E$ and $e$ , etc.) | each entry; 0.5 |
| 2026-09-29 | symbols added to the canon (constraint $C$ , work $W$ ) and the derivation document's $\mathcal{C}_n$ , $\mathcal{W}_n$ (distinguished only by decoration); $\mathcal{K}$ and the knee value $k$ | [Active Elements](#^active-elements), [Target Physical State](#^target-physical-state), [Evaluation Gauge](#^evaluation-gauge) |
| 2026-09-29 | the permitted uses of evaluation outputs written too narrowly | [Evaluation Output](#^evaluation-output) |
| 2026-09-29 | the direction of the difference $\Delta$ (forward and backward) | 2.4 |
| 2026-09-29 | the number of records and the absolute value ( $\lvert\cdot\rvert$ ) | [Event History](#^event-history) |
| 2026-09-29 | the auxiliary structural quantities of canon v2.4 ( $\omega$ , $\mathrm{Phase}$ , $C$ , $W$ , $\mathrm{entropy}$ ) were missing from the dictionary; $\omega$ was also called "transition-continuation quantity" (docs Chapter 12) | [Structural Continuity](#^structural-continuity), [Transition Phase](#^transition-phase), [Constraint](#^external-constraint), [Work](#^work-quantity), [Entropy Quantity](#^entropy-quantity) |
| 2026-09-30 | 余裕 and 余白 (the total width $\tau$ and the remainder $M_\tau$ were both called 余裕 in Japanese) | [Remaining Absorption Margin](#^remaining-absorption-margin), [Remaining Ratio Margin](#^remaining-ratio-margin) |
| 2026-09-30 | the constraint $C$ (a condition) and the applied action $a_n$ (an allocated input) | [Constraint](#^external-constraint), [Applied Action](#^applied-action) |
| 2026-09-30 | the residual $r$ and the boundary approach ratio $R$ (distinguished only by case); the rule against distinguishing by typeface or case alone was made normative in FORMULA §7 | 0.5, 2.2 |
| 2026-10-22 | signs before an irreversible transition written only as "visualized" or "visible", and observable physical events (seen, heard, felt, read on instruments) | [Target Physical State](#^target-physical-state), [Event History](#^event-history) |
| 2026-10-22 | the canonical double fluctuation and the paper series' method name "double-fluctuation nominal calculation" | [Double Fluctuation](#^double-fluctuation) |
| 2026-10-23 | expecting double fluctuation to warn earlier than the trend of $R$ | [Double Fluctuation](#^double-fluctuation) |
| 2026-11-08 | allowable range and absorption thickness $\tau$ (which is not a semantic tolerance width); English "tolerance" is easily read as fault tolerance or a single-value deviation | [Allowable Range](#^allowable-range), [Absorption Thickness](#^absorption-thickness) |
| 2026-11-12 | fact, event, phenomenon, and 現実 were not distinguished ("fact/event" as one term; most of the 48 uses of 現実の〜 meant reality) | [Fact](#^fact), [Event](#^event), [Phenomenon](#^phenomenon), [Situation at Hand](#^situation-at-hand) |
| 2026-11-12 | the ranges of reality and existence; "actuality" was nearly assigned as the English for 実在 | [Reality](#^reality), [Existence](#^existence) |
| 2026-11-12 | treating a number such as an average (existence other than reality) as a real event | [Event](#^event), [Reality](#^reality) |
| 2026-11-13 | placing phenomenon below event and limiting event to occurrences within reality; the phrase "存在するが実在しない" (reads as a contradiction in everyday Japanese) | [Event](#^event), [Phenomenon](#^phenomenon), [Reality](#^reality), [Existence](#^existence) |
| 2026-11-16 | the action penetration term and the earlier name \"reversible penetration\" or the action $a_n$ itself; the \"residual\" of the residual penetration term and the Residual $\xi$; the threshold margin and the remaining absorption margin (equal only at $\theta=1$); the \"composition\" of the composition term and the composition rule | [Action Penetration Term](#^action-penetration-term), [Residual Penetration Term](#^residual-penetration-term), [Threshold Margin](#^threshold-margin), [Composition Term](#^composition-term) |
| 2026-11-18 | the word "exit" making the end look single, and the place to keep unknowns per branch | [Branch Point](#^branch-point) |
| 2026-11-18 | a declaration (rule) that does not fit the target, and invalid or unknown data | [Declaration Misfit](#^declaration-misfit), [Confession](#^confession) |
| 2026-11-18 | ledger record fields and the decision-sufficient state | [Ledger Record Fields](#^ledger-record-fields), [Decision-Sufficient State](#^decision-sufficient-state) |
| 2026-11-20 | a function of the same form as the second-order residual gate was applied both to the residual $\xi$ (the difference from the reference state; precision complement of a computation) and to the delayed-reference residual (the difference from one's own past position; damping of a real machine). The function has the same form, but the meaning of the input and the use differ | [Residual](#^residual) |

---

**Copyright (c) 2026 M-Tokuni — Nomological Ring Axioms / Intensional Dynamics Engine**
