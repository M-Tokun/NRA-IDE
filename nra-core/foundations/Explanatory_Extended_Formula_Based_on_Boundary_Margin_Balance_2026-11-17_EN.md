---
id: DRAFT-BOUNDARY-MARGIN-BALANCE-20261117-EN
kind: draft
created: 2026-11-17
author: M-Tokuni
status: Non-canonical explanatory draft. Derived algebraically and checked with exact rational arithmetic under the stated conditions. No canonical adoption is implied.
title: "An Extended Formula for the Boundary Margin Balance — Tracking Change and Boundary Attainment from the Primary Formula"
related:
  - DRAFT-BOUNDARY-MARGIN-BALANCE-20261117
  - DRAFT-OPEN-SYSTEM-R-DECOMPOSITION-20261116
  - LOCAL-REVIEW-OPEN-DYNAMICS-SECOND-20261116
---

# An Extended Formula for the Boundary Margin Balance

[Japanese original](./境界余白の収支による説明用拡張式_2026-11-17.md) · Non-canonical explanatory draft

## 1. Why formulate a balance equation?

The Primary Formula of NRA-IDE expresses the relationship between accumulated deviation and absorption thickness in a compact form.

$$
R_n=\frac{\delta_n}{\tau_n}
\tag{1}
$$

This brevity makes the formula a useful starting point, but leaves three questions open. What changed to bring the structure closer to a boundary? Which changes reduced the margin and which increased it? Under what conditions will the next event exhaust the remaining margin?

We answer these questions by tracking **the balance of the margin relative to a fixed boundary**. Expanding the relationships in the Primary Formula lets us specify the meaning, sign and units of each term, the observations it requires and the conditions under which the calculation must stop. We claim neither mathematical novelty nor the discovery of a new physical law.

The central equation follows. Sections 3–5 define the symbols and the conditions under which it holds.

$$
\boxed{
m_{\theta,n}
=m_{\theta,n-1}
-\Delta q_n-\Delta p_n
+\theta\Delta\tau^{\mathrm{deg}}_n
+\theta\Delta\tau^{\mathrm{comp}}_n
}
\tag{2}
$$

The current margin equals the previous margin plus the contribution of each physical change. This identity extends the threshold margin from the earlier draft to describe individual updates and their cumulative effects. It introduces no third canonical IDE calculation system.

## 2. How the formulation developed

The table draws on cross-references among the archived documents and the user's stated purpose for this work. File timestamps alone cannot establish the full sequence in which the documents were written.

| Source or stage | Question or concern | What carries forward | How this draft addresses it |
|---|---|---|---|
| [Notes on a practical formula for open systems](../../note/06_対話セッション記録/現実の開放系を記述する「泥臭い応用式」の骨格計算不可能性と「不明」を内包する構造動力学.md) | Real systems involve internal actions, interactions with their surroundings and unforeseen events. | Connect changes in the field to the Primary Formula. | Account for observed action, residual deviation and changes in thickness. Never add an unknown as a physical term. |
| [Notes on an open dynamic structural formula](../../note/06_対話セッション記録/NRA-IDE_開いた動的構造式.md) | Distinguish existence, state, boundary, transition and history. | Separate changes in the target from observation, description and evaluation. | Use these distinctions to decide which inputs are admissible. |
| [Comparative review and corrections](../../note/06_対話セッション記録/NRA-IDE_開いた動的構造式と泥臭い応用式の対照精査および正典v2.5整合報告.md) | How can the proposals be related to the canon? | Return to the canonical definitions. | Distinguish a proposed correspondence, its approval and its algebraic validity. |
| [Review record, §8](../../note/06_対話セッション記録/NRA-IDE_開いた動的構造式と泥臭い応用式の対照精査および正典v2.5整合報告.md#8-精査報告第一精査別視点第二精査) | Recheck the claim that the correspondence was complete. | Document symbols, observation requirements and unresolved issues. | The number of review findings alone says little about the value of formulating an equation. |
| [November 16 draft](./Decomposing_the_Boundary_Approach_Ratio_Draft_2026-11-16_EN.md) | Derive the components of boundary approach, its residual part and the threshold margin from the Primary Formula. | Retain the four paths and the existing definition of threshold margin. | Use these equations to relate margin updates, accumulation and boundary attainment. |
| Purpose clarified on November 17, 2026 | The basic formula alone can be hard to interpret. An explicit boundary should make explanations more consistent. | **Begin the review by asking why the equation is needed.** | Trace each relationship back to the rules that imply it, then delimit the conditions under which it holds. |

The local list of pending approvals (`local_reports/承認待ち一覧.md`) marks PEND-001 as complete. It covers the November 16 draft, its checks and seven dictionary entries. This separate explanatory draft leaves those approved materials intact.

The earlier second review (`local_reports/open_dynamics_second_review_20261116/REPORT.md`, local only) consulted only §§4 and 7–10 of that draft. It did not review §3, the core formulation, in full. Here we return to the purpose and derivation of the equations. The earlier findings document how the work developed. Their scope differs from the question addressed here.

## 3. Conditions fixed by the canon

The governing references are [AXIOMS.md v2.5](../../theory/AXIOMS.md), its machine-readable counterpart [axioms.json](../../theory/axioms.json) and [FORMULA.md v2.2](../../FORMULA.md). The term *threshold margin* and its notation follow the [Japanese dictionary](../../dictionary/NRA-IDE_Dictionary_JP.md#threshold-margin), its [English counterpart](../../dictionary/NRA-IDE_Dictionary_EN.md#threshold-margin) and the earlier draft. The following conditions remain fixed regardless of the result.

- Before evaluation, fix the target, rupture mode, units, source, time, rules for projection, decomposition and combining thicknesses, and thresholds.
- Compare observations within one evaluation declaration. Do not use this equation to join evaluations across a change of declaration.
- Accumulated deviation must be finite and nonnegative. Absorption thickness must be finite and positive. Obtain each value from Cause-Side observations or Cause-Side conversion rules fixed before evaluation.
- Use the canonical decomposition.

$$
\delta_n=q_n+p_n,\qquad q_n,p_n\ge0,
\qquad
\tau_n=\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_n}\bigr),
\qquad
\tau^{[e]}_n=(1-\lambda^{[e]}_n)\tau^{[e]}_0
\tag{3}
$$

During an evaluation, neither residual deviation nor the degradation fraction of an existing element can decrease. The increment in the reversible component measures the change in the component produced by the action. It does not measure the action itself. Under the canonical rules, a temporary narrowing of the receiving width counts toward the reversible component. Counting it again as a loss of thickness would duplicate the same change.

The terms in the balance share a common unit $u$. The ratio $R$, the threshold $\theta$ and the degradation fraction are dimensionless. Similarity between physical phenomena does not justify adding quantities of different dimensions.

### Three kinds of boundary and four kinds of transition

| Boundary | Treatment in this draft |
|---|---|
| Physical boundaries and connections of the target | Count an influence as a change in the target only if it was observed and a predefined rule can convert it. Record the addition or removal of a structural element as a composition update. |
| Scope of the target under the evaluation declaration | The scope is a prerequisite. If it must change, end the old evaluation and pass to a new declaration. |
| Evaluation threshold | Fix the reference against which the margin is measured. Never adjust it in response to the calculated margin. |

Record four kinds of change separately. These are updates to the target's physical state, updates to its composition, transitions in the evaluation state and latch, and changes of evaluation declaration. Equation (2) directly describes updates to the target within a single declaration and their contributions to the threshold margin. The canon governs states, execution authority and the latch.

## 4. From the Primary Formula to the threshold margin

Fix $\theta$ at one of the canonical thresholds for warning, handoff, onset of irreversible transition or complete rupture. Use the earlier draft's definition of the threshold margin.

$$
m_{\theta,n}=\theta\tau_n-\delta_n
=\theta\tau_n-q_n-p_n
=\tau_n(\theta-R_n)
\tag{4}
$$

Positive thickness gives the following equivalences.

$$
\begin{aligned}
m_{\theta,n}>0&\iff R_n<\theta,\\
m_{\theta,n}=0&\iff R_n=\theta,\\
m_{\theta,n}<0&\iff R_n>\theta.
\end{aligned}
\tag{5}
$$

We can now replace vague descriptions such as “close” or “still some room” with a precise question. **How many units of margin remain, and to which threshold?** Only when $\theta=1$ does the result equal the canonical remaining absorption margin $M_\tau$. Keep this quantity distinct from margins to other thresholds and from the dimensionless remaining ratio margin $M_R$.

At a given observation time, the margins preserve the ordering of the thresholds.

$$
m_{\theta_2,n}-m_{\theta_1,n}
=(\theta_2-\theta_1)\tau_n>0\qquad(\theta_2>\theta_1)
\tag{6}
$$

For example, the margin to handoff can still be positive when the margin to warning is already negative. The sign locates the structure relative to the specified threshold at that instant. It establishes neither the safety of the structure as a whole nor permission to resume normal operation.

## 5. Deriving the extended formula

### 5.1 Updating the margin from totals alone

Subtract the previous definition of the margin from the current one.

$$
\begin{aligned}
m_{\theta,n}-m_{\theta,n-1}
&=\theta(\tau_n-\tau_{n-1})-(\delta_n-\delta_{n-1}),\\
\therefore\quad
\boxed{m_{\theta,n}=m_{\theta,n-1}-(\Delta\delta_n-\theta\Delta\tau_n)}.
\end{aligned}
\tag{7}
$$

Equation (7) requires only the values of $\delta,\tau$ before and after the update under the same declaration and a fixed threshold. It cannot by itself identify the paths that produced the change.

### 5.2 Four contributions when the components are known

Following the earlier draft, split the thickness change into the change under the old composition and the effect of updating the composition.

$$
\begin{aligned}
\Delta\tau^{\mathrm{deg}}_n
&=\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_{n-1}}\bigr)-\tau_{n-1},\\
\Delta\tau^{\mathrm{comp}}_n
&=\tau_n-\mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_{n-1}}\bigr),\\
\Delta\tau_n&=\Delta\tau^{\mathrm{deg}}_n+\Delta\tau^{\mathrm{comp}}_n.
\end{aligned}
\tag{8}
$$

This decomposition requires a fixed thickness composition rule and the post-update thickness of every element in the old composition, obtained through the prescribed observations and conversions. If the value for a removed element is unavailable, never substitute zero or its last observed value automatically. Observed totals still allow Eq. (7). Leave Eq. (8) and the four contributions uncomputed.

If the degradation fraction of each element in the old composition stays constant or increases, and the thickness composition rule is nondecreasing in each argument, the thickness change under the old composition is nonpositive. The change in residual deviation is also constrained to be nonnegative.

Substitute $\Delta\delta_n=\Delta q_n+\Delta p_n$ and Eq. (8) into Eq. (7).

$$
\boxed{
\underbrace{m_{\theta,n}}_{\text{current margin}}
=\underbrace{m_{\theta,n-1}}_{\text{previous margin}}
-\underbrace{\Delta q_n}_{\text{reversible increment}}
-\underbrace{\Delta p_n}_{\text{residual increment}}
+\underbrace{\theta\Delta\tau^{\mathrm{deg}}_n}_{\text{old composition thickness effect}}
+\underbrace{\theta\Delta\tau^{\mathrm{comp}}_n}_{\text{composition update effect}}
}
\tag{9}
$$

| Contribution | Sign of the effect on the margin | Interpretation |
|---|---|---|
| $-\Delta q_n$ | Either sign | An increase in the reversible component uses margin. A decrease restores the same amount of margin. |
| $-\Delta p_n$ | Nonpositive | An increase in residual deviation consumes margin. |
| $\theta\Delta\tau^{\mathrm{deg}}_n$ | Nonpositive | Loss of thickness under the old composition reduces the margin. At $\theta=0$ this contribution is zero. |
| $\theta\Delta\tau^{\mathrm{comp}}_n$ | Depends on the measured values and the thickness composition rule | Convert the change in effective thickness due to the composition update into a change in margin at the fixed threshold. |

The operation name “addition” alone cannot determine the contribution. An addition increases the margin to the extent that it increases effective thickness, but some compositions yield zero effect. Removal within an evaluation is admissible only if it cannot increase thickness. When removal increases total thickness, as it can in a series system governed by the minimum, the canon requires a change of declaration.

The action penetration term and the other terms in the earlier draft are dimensionless contributions to the increment in R. The four contributions here carry units and describe the increment in threshold margin. To avoid using one name for two quantities, we identify each change by its contribution to the margin.

### 5.3 Decomposition order and double counting

Equation (8) specifies an order for the calculation. First evaluate the change in thickness under the old composition, then take the difference due to the composition update. With a nonlinear combining rule, another order can give different contributions. Keep the convention fixed throughout. The calculation order makes no claim about the actual sequence of physical events.

Count each physical change once under the canonical decomposition rules fixed in advance. When one record contains several distinct changes, identify and allocate them separately. Having four terms in Eq. (9) does not justify counting the same damage as both residual deviation and degradation.

## 6. Preserving the sequence of changes and identifying when a boundary is reached

### 6.1 Accumulating observed updates

Sum Eq. (7) under the same threshold and evaluation declaration.

$$
\boxed{
m_{\theta,n}=m_{\theta,0}
-\sum_{j=1}^{n}(\Delta\delta_j-\theta\Delta\tau_j)
}
\tag{10}
$$

When all four contributions are known, expand each parenthesized term using Eq. (9). This preserves earlier records and lets us trace which updates consumed margin.

When observations are missing, distinguish the difference between observed endpoints from the contributions of the intervening events. The endpoint difference cannot recover an unobserved path or the time of a boundary crossing. Two observations showing a return to the same R cannot rule out an irreversible transition in between.

### 6.2 Boundary condition for the next update

If thickness at the next update is positive, Eqs. (5) and (7) imply the following equivalence.

$$
\boxed{
R_{n+1}\ge\theta
\iff
m_{\theta,n+1}\le0
\iff
\Delta\delta_{n+1}-\theta\Delta\tau_{n+1}\ge m_{\theta,n}
}
\tag{11}
$$

This is the central boundary calculation. It identifies **which combinations of changes exhaust the margin to a fixed boundary** without predicting the time or magnitude of the event. If the current position is confirmed to be below the boundary, the condition describes reaching or crossing it at the next update. If the position is already at or above the boundary, distinguish that situation from a new crossing.

When all four contributions are available, expand the change on the left of the final inequality as follows.

$$
\Delta q_{n+1}+\Delta p_{n+1}
-\theta\Delta\tau^{\mathrm{deg}}_{n+1}
-\theta\Delta\tau^{\mathrm{comp}}_{n+1}
\ge m_{\theta,n}
\tag{12}
$$

If the values for the next update are hypothetical, label the comparison as conditional and distinguish the assumed values from observations. Never infer that the boundary remains unreached by filling unknowns with provisional zeros.

### 6.3 Setting the reversible component to zero for comparison while retaining history

For this comparison, use the residual deviation and thickness observed at the same instant. Hold both fixed and set only the reversible component to zero.

$$
\theta\tau_n-p_n=m_{\theta,n}+q_n
\tag{13}
$$

Thus $p_n<\theta\tau_n$ is necessary and sufficient for the ratio in this comparison to lie strictly below the threshold. Equality places it exactly on the boundary. Holding thickness and residual deviation fixed is an assumption of the comparison. If the action is actually removed, new observations are needed to establish how either quantity changes.

The same R can also arise from different proportions of reversible and residual deviation. Totals alone cannot support a claim that stopping the action will restore the earlier state.

Once set, the irreversible latch remains set even if the margin later becomes positive. Preserve the fixed testimony after the complete rupture boundary is reached, as the canon requires. Recalculating the margin never erases history.

## 7. Worked example across successive updates

These synthetic values illustrate the calculation. Use a common unit $u$ and combine thicknesses by addition. Before evaluation, fix the example thresholds at 0.5 for warning, 0.7 for handoff, 0.9 for irreversible transition and 1 for complete rupture. The values are illustrative and have no claim to be measurements or universal thresholds.

The original structural element has a declared thickness of 10. Its degradation fraction progresses from 0.1 to 0.2 to 0.25. At update 3, add another element of thickness 4. The original element retains its degradation fraction of 0.25, and residual deviation remains 1.5.

| Update | Assumed observation or comparison | q | p | Effective thickness | δ | Exact R | Margin to handoff |
|---|---|---:|---:|---:|---:|---:|---:|
| 0 | Baseline | 2 | 1 | 9 | 3 | 1/3 | 3.3 |
| 1 | Increases in the reversible component, residual deviation and degradation | 3.5 | 1.5 | 8 | 5 | 5/8 | 0.6 |
| 2 | Reversible component increases and degradation progresses | 3.75 | 1.5 | 7.5 | 5.25 | 7/10 | 0 |
| 3 | Addition of an element | 3.75 | 1.5 | 11.5 | 5.25 | 21/46 | 2.8 |
| 4 | Comparison only, with q set to zero and p and thickness held at update 3 values | 0 | 1.5 | 11.5 | 1.5 | 3/23 | 6.55 |

These snapshots illustrate a calculation. They provide no procedure for autonomous operation. In particular, the formula grants no authority to act after reaching the handoff threshold.

| Update | Reversible component | Residual increment | Thickness change under old composition | Composition update | Net change in margin |
|---|---:|---:|---:|---:|---:|
| 0→1 | -1.5 | -0.5 | -0.7 | 0 | -2.7 |
| 1→2 | -0.25 | 0 | -0.35 | 0 | -0.6 |
| 2→3 | 0 | 0 | 0 | +2.8 | +2.8 |
| 3→4 | +3.75 | 0 | 0 | 0 | +3.75 |

At update 1, three changes consume 2.7 of the initial 3.3 units of margin, leaving 0.6. At update 2, the reversible component increases by 0.25. The thickness loss of 0.5, weighted by the threshold of 0.7, costs another 0.35. Together they exhaust the remaining 0.6. At update 3, adding 4 units of thickness increases the margin by 2.8. At update 4, setting the reversible component to zero for comparison increases the margin by 3.75. Residual deviation and the damage to the original element persist.

For example, start at update 1 and reduce thickness by 0.5. Increases of 0.2, 0.25 and 0.3 in the reversible component give next margins of 0.05, 0 and -0.05, respectively. Exact arithmetic distinguishes positions just below, exactly at and just above the threshold.

In a separate example, q=7, p=2 and thickness 10 give R=0.9 and set the latch. If q then falls to zero, R becomes 0.2 and the margin to handoff becomes 5. The irreversible latch remains set. The geometric position changes while the restriction imposed by history persists.

## 8. What the available information establishes

| Available information | What it establishes | What remains undetermined from this information alone |
|---|---|---|
| Simultaneous δ and τ with a fixed threshold | Margin and instantaneous position in Eqs. (4) and (5) | Reversible and residual components, intervening history |
| Comparable values of δ and τ before and after an update | Total balance in Eq. (7) | Four individual contributions, time of an intervening crossing |
| Values of q and p before and after an update | Contributions of the reversible component and residual deviation, comparison in Eq. (13) with residual deviation and thickness held fixed | Contributions from individual element degradation and changes in composition |
| Fixed thickness composition rule and the thicknesses for the old and new compositions required by Eq. (8) | Four contributions in Eq. (9) | Other rupture modes, unobserved changes |
| Threshold attainment history and canonical latch record | Current position alongside continuing restrictions | Release of the latch on the basis of instantaneous values alone |

These limits keep interpretations consistent. Where information is missing, do not transfer the meaning of one term to another or treat an assumption as an observation.

Use the following sequence to check whether the explanatory equations apply. A deployed client requires its own implementation of authority controls.

```text
10 Check that the target, unit, evaluation declaration and fixed threshold correspond.
11 IF the declarations being compared differ: GOTO 90
20 IF a required target, unit, source, time or rule is unknown: GOTO 91
30 IF a known input is invalid or nonfinite: GOTO 91
40 IF a required observation channel supplies no value: GOTO 92
50 IF thickness or deviation is negative: GOTO 91
51 IF thickness is zero: GOTO 93
60 Use observed values to calculate the total margin and its balance.
70 IF component observations are insufficient: GOTO 80
75 Calculate the four contributions using the predefined rules and Eq. (8).
80 Report totals, available components, uncomputed components, sources and history together.
81 Preserve canonical states, latch, testimony and authority controls. END
90 Record a declaration switch. Do not compare across declarations. END
91 CONFESSION. Stop affected calculations and leave missing values unfilled. END
92 Record NOT_OBSERVABLE and the reason for the gap. Do not infer current R or margin. END
93 OUT_OF_DESCRIPTION_DOMAIN. Skip boundary judgments based on R. END
```

When an observation is missing, retain the last valid value with its observation time. Never treat it as a current observation. Continue independent observations and recordkeeping. Equations (4)–(12) allow $\theta=0$ because none divides by the threshold. At $\tau=0$, the arithmetic expression for the margin can still be evaluated, but the equivalences involving R no longer apply.

## 9. Validity and scope of verification

Equation (7) follows by subtracting two instances of the definition. Equation (9) substitutes the canonical decomposition and the fixed convention for splitting the thickness change. Equation (10) follows by telescoping the sum, and Eq. (11) by transforming the inequality using positive thickness. These derivations establish algebraic validity under the stated conditions. A finite set of examples alone cannot prove a universal claim.

The [verification script](./boundary_margin_balance_check_20261117.py) uses exact rational arithmetic from the Python standard library. It checks the total balance, the four contributions, agreement with the earlier decomposition of R, positions immediately before, at and after the boundary, zero threshold, zero deviation, exceptional inputs, history, the latch and insufficient information. The original run passed 16,525 checks. These checks do not represent 16,525 independent field experiments.

Consolidating two records into one in commit `17f457e` reduced the source checks from 13 to 12 and the total to 16,524. The current public run covers 16,523 checks across 18 groups. All 16,512 mathematical and conditional checks and all 11 integrity checks on Git-tracked sources must pass. The `--local-only` option checks only the local list of pending approvals. Its result and count are independent of the public run.

The original local verification record (`local_reports/boundary_margin_balance_20261117/REPORT.md`) documents checks of meaning, units and consistency with the canon, together with a separate review of state transitions and missing observations. At that time, the hashes of 13 files, including the canonical references, dictionaries, original paper and dialogue records, matched their values at the start of verification.

The result is an explanatory identity. Each domain still requires empirical validation of the methods used to measure δ, τ and their components. The identity neither predicts unknown future events nor adds an unknown as a physical term. It gives a consistent explanation whenever the same evidence and conditions apply.

## References

- [AXIOMS.md](../../theory/AXIOMS.md) v2.5, §§5, 6, 7, 9–12, 14 and 15.
- [FORMULA.md](../../FORMULA.md) v2.2, §§0.5, 1, 2, 4.7, 6 and 7.
- [Decomposing the Boundary-Approach Ratio](./Decomposing_the_Boundary_Approach_Ratio_Draft_2026-11-16_EN.md), Eqs. (1)–(5) and §10.
- [NRA-IDE Dictionary](../../dictionary/NRA-IDE_Dictionary_EN.md), entries on Threshold Margin, Active Elements, Thickness Composition Rule, Reversible Deviation and Residual Deviation.
- [Axis Boundary Reasoning](../../skills/axis-boundary-reasoning/SKILL.md) guides the search for evidence and the identification of limits on applicability. It confers no authority to add symbols or canonical definitions.
