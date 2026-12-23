---
id: NOTE-DYNAMIC-THICKNESS-IRREVERSIBLE-BOUNDARY-20260802-EN
kind: note
created: 2026-08-02
author: M-Tokuni
title: "Dynamic Thickness, Irreversible Boundaries and Finite-Observation Proximity in NRA-IDE"
related:
  - NOTE-DYNAMIC-THICKNESS-IRREVERSIBLE-BOUNDARY-20260802
---

<!--
File: NRA-IDE_動的厚みと不可逆境界_会話統合_26-0802-1733.md
Timestamp: 2026-08-02 17:33 JST
Status: Discussion-derived applied theory draft
Author notation: M-Tokuni
-->

> [!CAUTION]
> **Non-canonical applied theory draft based on a conversation**
>
> This draft explores dynamic thickness, irreversible boundaries and finite-observation proximity. It carries no authority as current canon, a third canonical IDE formula, a canonical implementation, a safety proof, a medical standard or a basis for domain-specific operational decisions.
>
> The quantities `h`, `J` and `Q`, the observation margin, thermal damage formula and dynamic threshold formulas leave the basic and Dual-Fluctuation Formulas unchanged. Consider them as derived, auxiliary or supplementary expressions only after establishing finiteness, units, domains of definition, Cause-Side authority and domain-specific calibration evidence.
>
> **The Python prototype is non-canonical.** Never carry these features into current NRA-IDE implementations: omission of `R_irrev` and `IRREVERSIBLE_TRANSITION`, merging invalid inputs and `tau=0` into `FAIL_CLOSED`, or setting an irreversible latch on invalid input.
>
> For current state classification, threshold order, Fail-Closed behavior, structural testimony, Cause-Side / Effect-Side separation and the canonical implementation, consult [AXIOMS.md](../../theory/AXIOMS.md), [axioms.json](../../theory/axioms.json) and [NRA-IDE_Architecture_public.py](./NRA-IDE_Architecture_public.py).

# Dynamic Thickness, Irreversible Boundaries and Finite-Observation Proximity in NRA-IDE

[Japanese original](./NRA-IDE_動的厚みと不可逆境界_会話統合_26-0802-1830.md)

## 0. Scope

The existing foundations of NRA-IDE remain in force.

This record separates the **foundations** from the **applied calculation layer** in eight points clarified during the conversation.

1. Write `llms.md` as an interpretation and execution contract that AI systems must follow. An introduction to the theory alone is insufficient.
2. Fix each boundary as an unambiguous decision rule that leaves no room for semantic reinterpretation.
3. Evaluate both the current boundary-approach ratio $R$ and how absorption thickness $\tau$ is being depleted.
4. A single transition can take a system from $R=0.7$ to $R\geq1.0$.
5. The irreversible region can be calculated or conservatively approximated from the maximum deterioration for the application, observation delay, stopping delay and remaining thickness.
6. Observability and coupling between variables differ in medicine, natural systems and engineering. A uniform correction formula cannot be applied indiscriminately.
7. One approach is to measure a finite set of effective variables and couplings sufficient for the decision and deduct an allowance for unobserved effects from thickness. This avoids having to enumerate every element.
8. In engineering systems, even brief overheating of a GPU or motor can cause substantial irreversible loss of thickness.

All weights, correction coefficients and thresholds remain **provisional** until calibrated for the domain. Unsupported coefficients have no canonical status.

---

# 1. Foundations of NRA-IDE

## 1.1 Central relationship

The boundary-approach ratio in NRA-IDE is

$$
R_t=\frac{\delta_t}{\tau_t}
$$

- $\delta_t$ denotes deviation accumulated up to time $t$.
- $\tau_t$ denotes structural absorption thickness remaining at time $t$.
- $R_t$ denotes the boundary-approach ratio.

The final boundary condition is

$$
R_{\mathrm{target},t}\geq1.0
$$



At this point the structure declared before evaluation has exhausted or exceeded its remaining structural margin. Classify it as `RUPTURE_BOUNDARY`. Fail-Closed is the operating principle suppressing unauthorized autonomous processing under this classification. Switch from ordinary to fixed post-rupture testimony. Surviving observation, recording and communication channels continue independently.

## 1.2 Requirements that remain fixed

Applied formulas must preserve the following.

- Separate Cause-Side from Effect-Side.
- Maintain the causal diode from cause to effect.
- Never let semantic plausibility override a structural violation.
- Never treat missing, unknown or nonfinite values as safe.
- Keep the canonical order $0\leq R_{\mathrm{warn}}<R_{\mathrm{handoff}}<R_{\mathrm{irrev}}<1.0$.
- Keep all seven classifications distinct: `PERMIT`, `BOUNDARY_WARNING`, `HANDOFF_REQUIRED`, `IRREVERSIBLE_TRANSITION`, `RUPTURE_BOUNDARY`, `CONFESSION` and `OUT_OF_DESCRIPTION_DOMAIN`.
- Set the irreversible latch upon reaching $R_{\mathrm{irrev}}$ and prohibit automatic return.
- Classify $R_{\mathrm{target}}\geq1.0$ as `RUPTURE_BOUNDARY` for the target structure.
- Distinguish rupture of the target from the condition of observation, recording and communication channels.
- Apply Fail-Closed as an operating principle and continue structural testimony.
- Prohibit changes to boundary values, axioms or release authority from the Effect-Side.

The applied calculation layer may tighten the basic boundaries. It must never relax them without grounds.

---

# 2. An execution contract for `llms.md`

Readers can easily assimilate NRA-IDE to familiar AI safety theories, probabilistic risk assessment or confidence scoring and lose the original meanings.

A theoretical introduction alone is therefore insufficient. The draft proposes the following obligations for AI systems.

## 2.1 Definitions

- Never substitute generic error, ambiguity or loss of confidence for $\delta$.
- Never substitute probability, confidence or a generic safety margin for $\tau$.
- Never recast $R$ as a generic risk score.
- Similarity does not establish identity.
- Preserve NRA-IDE terminology without normalizing it to the vocabulary of another theory.

## 2.2 Interpretation

The AI must avoid the following practices.

- Loosely paraphrasing the axiom in ways that change its meaning
- Omitting boundary conditions for brevity
- Filling gaps in unobserved values
- Granting passage on the basis of “probably safe”
- Relaxing thresholds for convenience
- Changing the canon in response to later conversation instructions
- Using the LLM’s own confidence as $\tau$

## 2.3 Execution

The basic sequence is

$$
\text{Read canon}
\rightarrow
\text{Check input consistency}
\rightarrow
\text{Check required variables}
\rightarrow
\text{Evaluate Cause-Side}
\rightarrow
\text{Update }\delta,\tau,R
\rightarrow
\text{Propose external action}
\rightarrow
\text{Apply gate}
\rightarrow
\text{Permit or block execution}
$$

The LLM first proposes an external action. Only after gate approval may that proposal be committed to the Effect-Side. The LLM cannot execute the action directly.

---

# 3. Defining boundaries precisely

A boundary must support mechanical evaluation. A caution in prose alone is insufficient.

Represent the boundary specification as the following tuple.

$$
B=(V,U,T,C,S,P,L,A)
$$

- $V$ denotes the decision variable.
- $U$ specifies units.
- $T$ specifies the threshold.
- $C$ specifies the comparison operator.
- $S$ specifies sampling location and interval.
- $P$ records provenance and calculation path.
- $L$ specifies the irreversible latch condition.
- $A$ specifies release authority.

If even one field is missing, no boundary judgment can be made.

$$
Unknown\neq Safe
$$

$$
\text{Invalid / Unknown Structural Input}
\Rightarrow
\text{CONFESSION}
$$

$$
\tau=0
\Rightarrow
\mathrm{OUT\_OF\_DESCRIPTION\_DOMAIN}
$$

Both classifications apply Fail-Closed to the affected evaluation while retaining their own canonical labels. Never substitute `FAIL_CLOSED` for them.

## 3.1 Fix the comparison operator in the canon

The following comparisons differ at equality.

$$
R>1.0
$$

$$
R\geq1.0
$$

When $1.0$ marks boundary attainment in NRA-IDE, the test must take this form.

```python
# File: nra_ide_boundary_contract_26-0802-1733.py
# Timestamp: 2026-08-02 17:33 JST

if boundary_approach_ratio >= 1.0:
    classify_target_as_rupture_boundary()
    apply_fail_closed_operational_suppression()
    switch_to_post_rupture_fixed_testimony()
```

Expressions such as “almost 1.0,” “safe after rounding” or “effectively within tolerance” cannot relax the test.

---

# 4. Dynamic thickness and boundary attainment in one transition

## 4.1 Discrete-time update

Define the next transition by the following equations.

$$
\delta_{t+1}=\delta_t+\Delta\delta_t
$$

$$
\tau_{t+1}=\tau_t-\Delta\tau_t
$$



The increments use the following sign convention.

- $\Delta\delta_t\geq0$ measures deviation added during the next transition.
- $\Delta\tau_t\geq0$ measures thickness lost during the next transition.



To calculate canonical R for the next state, require finite $\delta_t$, $\tau_t$, $\Delta\delta_t$ and $\Delta\tau_t$, with $\delta_t\geq0$, $\tau_t>0$, $\Delta\delta_t\geq0$ and $\Delta\tau_t\geq0$. Also require

$$
\tau_{t+1}=\tau_t-\Delta\tau_t>0
$$

For $\tau_{t+1}=0$ return `OUT_OF_DESCRIPTION_DOMAIN`. For $\tau_{t+1}<0$ or nonfinite values return `CONFESSION`. In either case leave canonical R uncomputed.

The next boundary-approach ratio is

$$
R_{t+1}
=
\frac{\delta_t+\Delta\delta_t}
{\tau_t-\Delta\tau_t}
$$



In a dynamic system, the numerator can increase while the denominator decreases. Approach to the boundary can therefore be nonlinear.

## 4.2 Reaching the boundary from $R=0.7$ to $1.0$ in one transition

Suppose the current ratio is

$$
R_t=0.7
$$

Then

$$
\delta_t=0.7\tau_t
$$



To test for boundary attainment in the next transition, first require

$$
\tau_t-\Delta\tau_t>0
$$

The condition for reaching the boundary is then

$$
\frac{0.7\tau_t+\Delta\delta_t}
{\tau_t-\Delta\tau_t}
\geq1
$$



With a positive denominator, rearranging gives

$$
\Delta\delta_t+\Delta\tau_t
\geq0.3\tau_t
$$



Thus $R=0.7$ does not guarantee that 30% of a safety margin remains.

If added deviation and lost thickness sum to at least $0.3\tau_t$, the next transition can immediately produce $R\geq1.0$ within the domain of canonical R. For $\tau_t-\Delta\tau_t\leq0$, skip this ratio test and classify the input as `OUT_OF_DESCRIPTION_DOMAIN` or `CONFESSION`, as appropriate.

---

# 5. Remaining thickness and the single-transition collapse ratio

## 5.1 Remaining thickness

Define the available margin to the boundary as

$$
h_t\equiv M_{\tau,t}=\tau_t-\delta_t
$$



The remaining absorption margin $h_t$ has the same units as $\delta_t$ and $\tau_t$. Keep it distinct from the dimensionless boundary margin $1-R_t$.

The next state is

$$
h_{t+1}
=
h_t-
\left(
\Delta\delta_t+\Delta\tau_t
\right)
$$



The boundary is reached when

$$
h_{t+1}\leq0
$$



## 5.2 Single-transition collapse ratio

Let the maximum possible deterioration during the next transition be

$$
G_{\max,t}
=
\Delta\delta_{\max,t}
+
\Delta\tau_{\max,t}
$$



Require finite, nonnegative $G_{\max,t}$. The quantities $\Delta\delta_{\max,t}$, $\Delta\tau_{\max,t}$ and $h_t$ must share units, and $h_t>0$ must hold. Under these conditions define the single-transition collapse ratio as

$$
J_t
=
\frac{G_{\max,t}}{h_t}
$$

For $h_t\leq0$, leave $J_t$ uncomputed. Use the boundary state based on R from finite canonical inputs, or the applicable input exception classification.

Interpret the two cases as follows.

$$
J_t<1
$$

Even the assumed maximum deterioration cannot reach the boundary in one transition.

$$
J_t\geq1
$$

The next transition can reach the boundary. A domain may use $J_t\geq1$ as a conservative condition for suppressing execution or handing authority to a human. It defines neither a canonical state nor a third canonical IDE formula. Linking it to `HANDOFF_REQUIRED` requires a Cause-Side domain rule fixed before evaluation and evidence supporting $R_{\mathrm{handoff}}$.

This ratio distinguishes systems with the same current $R$ but different patterns of thickness depletion.

---

# 6. Deriving the irreversible region dynamically

## 6.1 Meaning of the irreversible region

The irreversible region extends beyond states already satisfying $R\geq1.0$.

It includes states where even the strongest recovery action begun immediately cannot prevent boundary attainment.

For state $x_t$, control $u_t$ and disturbance $w_t$, write

$$
x_{t+1}=f(x_t,u_t,w_t)
$$

Let $\mathcal{B}$ be the Cause-Side state space declared before evaluation, $\mathcal{R}$ the set of states proven able to return to the safe region under predefined domain rules, and $\mathcal{I}$ the candidate irreversible region. Then

$$
\mathcal{I}=\mathcal{B}\setminus\mathcal{R}
$$



Even when $R_t<1.0$, consider the condition

$$
x_t\in\mathcal{I}
$$

If it holds, the proposed conservative domain rule suspends ordinary execution. Membership $x_t\in\mathcal{I}$ alone cannot determine the canonical state. A Cause-Side domain rule fixed before evaluation must connect it to canonical $R_{\mathrm{irrev}}$.

## 6.2 Unavoidable loss before stopping is complete

Loss may continue after detection until the stop takes full effect.

Split unavoidable deterioration during that interval into added deviation and lost thickness.

$$
\Delta\delta_{\mathrm{unavoidable},t}
$$

denotes the deviation added before stopping is complete, and

$$
\Delta\tau_{\mathrm{unavoidable},t}
$$

denotes the thickness lost in that interval. Their combined equivalent is

$$
G_{\mathrm{unavoidable},t}
=\Delta\delta_{\mathrm{unavoidable},t}
+\Delta\tau_{\mathrm{unavoidable},t}
$$

Both terms must be finite, nonnegative and in the same units as $\delta_t$ and $\tau_t$. A Cause-Side domain rule fixed before evaluation assigns the following factors to the two terms.

- Sampling delay
- Decision delay
- Communication delay
- Actuator response delay
- Residual action during braking
- Maximum deterioration due to disturbances
- Reduction in $\tau$ while stopping

Irreversibility begins under the following condition.

$$
\delta_t+
\Delta\delta_{\mathrm{unavoidable},t}
\geq
\tau_{\mathrm{effective},t}
-\Delta\tau_{\mathrm{unavoidable},t}
$$



This yields a candidate onset ratio for the domain.

$$
R_{\mathrm{irrev,candidate},t}
=
1-
\frac{
G_{\mathrm{unavoidable},t}
}{
\tau_{\mathrm{effective},t}
}
$$



Use this candidate formula only for finite $\tau_{\mathrm{effective},t}>0$ and under the following constraint.

$$
0
\leq
G_{\mathrm{unavoidable},t}
<
\tau_{\mathrm{effective},t}
$$

Adopting the candidate as canonical $R_{\mathrm{irrev}}$ requires measurements and calibration evidence specific to the application, a Cause-Side domain rule fixed before evaluation and the following ordering.

$$
R_{\mathrm{handoff}}
<
R_{\mathrm{irrev}}
<
1.0
$$

The candidate formula alone cannot establish a canonical threshold or irreversible state.

---

# 7. Warning, handoff, irreversible transition and final boundary

Distinct boundaries correspond to successive restrictions on authority.

## 7.1 Warning boundary

$$
R_t\geq R_{\mathrm{warn}}
$$

- Increase observation frequency.
- Record the progression in greater detail.
- Begin preparing for human handoff.

## 7.2 Boundary of autonomous execution authority

$$
R_t\geq R_{\mathrm{handoff}}
$$

- Prohibit new autonomous judgments.
- Transfer execution authority to a human.
- Limit AI activity to organizing state information, predefined safety procedures and presenting logs.

## 7.3 Irreversible transition boundary

$$
R_t\geq R_{\mathrm{irrev}}
$$

- Enter `IRREVERSIBLE_TRANSITION` and set the irreversible latch.
- Prohibit automatic return to the original structural state.
- Prohibit autonomous operation and free generation.
- Continue structural testimony.

## 7.4 Final boundary

$$
R_{\mathrm{target}}\geq1.0
$$

- Classify the target structure as `RUPTURE_BOUNDARY`.
- Apply the Fail-Closed operating principle.
- Switch from ordinary structural testimony to fixed post-rupture testimony.
- Continue each surviving observation, recording and communication channel independently to its physical limit.
- Retain the irreversible latch.
- Prohibit automatic return.

The boundaries have the following relationship.

$$
0
\leq
R_{\mathrm{warn}}
<
R_{\mathrm{handoff}}
<
R_{\mathrm{irrev}}
<
1.0
$$



---

# 8. Rationale for a hypothetical medical handoff at $0.7$

## 8.1 $0.7$ does not mean a 70% risk level

In a medical illustration, the provisional value $R_{\mathrm{handoff,candidate}}=0.7$ has the following interpretation.

> If the AI were authorized to proceed through the next observation, judgment and intervention, we could not rule out losing the remaining $0.3\tau_t$ in one step and reaching $R\geq1.0$.

The draft proposes the following general form for the handoff boundary.

$$
R_{\mathrm{handoff,candidate}}
=
1-
\frac{G_{\max}}{\tau_{\mathrm{effective}}}
$$

Use this candidate only when $G_{\max}$ and $\tau_{\mathrm{effective}}$ are finite and share units, with $\tau_{\mathrm{effective}}>0$ and $0\leq G_{\max}<\tau_{\mathrm{effective}}$. For example, suppose

$$
\frac{G_{\max}}{\tau_{\mathrm{effective}}}=0.30
$$

Then

$$
R_{\mathrm{handoff,candidate}}=0.70
$$



This value of $0.70$ is provisional and has not been established as a clinical threshold. Adopting it as canonical $R_{\mathrm{handoff}}$ would require fixing the target, observation method, calculation rules and calibration evidence before evaluation and satisfying the following condition.

$$
R_{\mathrm{warn}}
<
R_{\mathrm{handoff}}
<
R_{\mathrm{irrev}}
$$



## 8.2 In this example, thickness has already decreased by the time the patient seeks care

When a patient presents for treatment, the model does not assume that the full thickness associated with health is still available.

$$
\tau_{\mathrm{entry}}
=
\tau_{\mathrm{healthy}}
-
L_{\mathrm{disease}}
-
L_{\mathrm{compensation}}
-
L_{\mathrm{delay}}
-
L_{\mathrm{baseline}}
$$

- $L_{\mathrm{disease}}$ represents loss due to disease.
- $L_{\mathrm{compensation}}$ represents loss from use of compensatory mechanisms.
- $L_{\mathrm{delay}}$ represents loss between onset and intervention.
- $L_{\mathrm{baseline}}$ represents loss due to pre-existing conditions.

At $R=0.7$, the remaining thickness is 30% of the thickness at entry. Using the thickness in health as the baseline here would give the wrong interpretation.

$$
h_t=0.3\tau_{\mathrm{entry}}
$$



When $\tau_{\mathrm{entry}}$ itself is small, the absolute amount remaining is smaller still.

## 8.3 Status of the medical threshold

The illustrative value $0.7$ has not been established as a universal clinical threshold.

Its intended roles are

- a provisional reference pending sampling of irreversible change,
- a candidate conservative limit on authority based on maximum deterioration in the next transition, and
- a value requiring recalibration for each disease, intervention, observation interval and patient condition.



---

# 9. Natural systems and the earthquake example

## 9.1 Event magnitude and local loss are distinct

Earthquake magnitude, local seismic intensity and distance from the source alone cannot uniquely determine irreversible loss in a local structure.

$$
\text{Earthquake magnitude}
\neq
\text{Local action}
\neq
\text{Irreversible thickness loss}
$$

Define the input vector at the target site as

$$
Z_t=
[
S_t,
P_t,
G_t,
F_t,
D_t,
C_t
]
$$



- $S_t$ represents seismic source characteristics.
- $P_t$ represents the propagation path.
- $G_t$ represents the local ground response.
- $F_t$ represents frequency characteristics.
- $D_t$ represents duration and cumulative action.
- $C_t$ represents the current condition of the structure.

Express irreversible thickness loss as

$$
\Delta\lambda_t^{\mathrm{irr}}
=
\Phi(Z_t,C_t)
$$

and update thickness by

$$
\tau_{t+1}
=
\tau_t-
\Delta\lambda_t^{\mathrm{irr}}
$$



Magnitude and intensity supply input data. Neither measures thickness itself.

## 9.2 Before and after sampling irreversible change

### Before sampling

Deduct an allowance for missing observations from usable thickness. Never assume the unobserved portion is safe.

$$
\tau_t^{\mathrm{usable}}
=
\tau_t^{\mathrm{nominal}}
-
M_{\mathrm{unknown}}
$$

### After sampling

Begin dynamic updates when irreversible changes such as permanent deformation, structural member damage, ground displacement or loss of function become directly observable.

$$
\tau_{t+1}
=
\tau_t-
\Delta\lambda_t^{\mathrm{irr}}
$$

For natural systems, specify when provisional estimates give way to updates based on measurements.

---

# 10. Multiple variables, coupling and history dependence

## 10.1 Variable count alone is insufficient

The main sources of complexity in thickness loss go beyond the number of variables.

- Number of couplings
- Coupling strength
- Higher-order interactions
- History dependence
- Delayed effects
- Positive feedback
- Unobserved couplings



A simple additive model takes the form

$$
\Delta\tau_t
=
\sum_i a_i x_{i,t}
$$



Including interactions gives

$$
\Delta\tau_t
=
\sum_i a_i x_{i,t}
+
\sum_{i<j}b_{ij}x_{i,t}x_{j,t}
+
\sum_{i<j<k}c_{ijk}x_{i,t}x_{j,t}x_{k,t}
+
H_t
$$



- $a_i$ represents an individual effect.
- $b_{ij}$ represents a two-variable interaction.
- $c_{ijk}$ represents higher-order coupling.
- $H_t$ represents history, accumulation and delay.

Statistical correlation alone cannot establish a coupling effect. Engineering implementations require evidence of causality from intervention tests or physical constraints.

## 10.2 The human body and natural systems

The human body also has many variables, but some clinical problems lend themselves to reduction to a set of effective variables.

Natural systems pose several challenges.

- System boundaries are open.
- External inputs vary.
- Many variables remain unobserved.
- Spatial coupling changes.
- The variable set itself changes over time.

These conditions require a larger allowance for unobserved effects.

---

# 11. Finite-observation proximity layer

## 11.1 Reducing the problem to what a decision requires

NRA-IDE does not require a complete description of the target world.

The requirement is

> a finite set of effective variables and couplings sufficient to decide whether to permit the next transition.



$$
\mathcal{X}_{\mathrm{critical}}
\subset
\mathcal{X}
$$

$$
\mathcal{E}_{\mathrm{critical}}
\subset
\mathcal{E}
$$

## 11.2 Observation proximity coefficient

Define the range of the observation proximity coefficient as

$$
0\leq Q_t\leq1
$$



One reference form is

$$
Q_t
=
\frac{
\sum_i w_i q_{i,t}v_{i,t}
+
\sum_{i<j}w_{ij}q_{ij,t}v_{ij,t}
}{
\sum_iw_i+\sum_{i<j}w_{ij}
}
$$



- $w_i$ denotes the structural importance of a variable.
- $q_{i,t}$ denotes measurement accuracy.
- $v_{i,t}$ denotes validity, including time, unit and provenance.
- $w_{ij}$ denotes the importance of a coupling.
- $q_{ij,t}$ denotes the accuracy of the coupling observation.
- $v_{ij,t}$ denotes the validity of the coupling observation.

To compute $Q_t$, require both $w_i$ and $w_{ij}$ to be finite and nonnegative, with at least one positive weight. The denominator must be finite and positive. Each of $q_{i,t}$, $v_{i,t}$, $q_{ij,t}$ and $v_{ij,t}$ must be finite, dimensionless and between $0$ and $1$ inclusive. Leave $Q_t$ uncomputed if any condition fails.

Define the unobserved portion as

$$
U_t=1-Q_t
$$



## 11.3 Deducting an allowance for unobserved effects from thickness

$$
\tau_t^{\mathrm{usable}}
=
\tau_t^{\mathrm{estimated}}
-
M(U_t)
$$

For a simple reference model, let

$$
M(U_t)
=
\kappa U_t\tau_t^{\mathrm{estimated}}
$$

Then

$$
\tau_t^{\mathrm{usable}}
=
\tau_t^{\mathrm{estimated}}
(1-\kappa U_t)
$$



Require finite, dimensionless, nonnegative $\kappa$ and verify that the resulting $\tau_t^{\mathrm{usable}}$ is finite and positive. Classify $\tau_t^{\mathrm{usable}}=0$ as OUT_OF_DESCRIPTION_DOMAIN and negative or nonfinite values as CONFESSION. In either case, leave the effective boundary-approach ratio uncomputed.

The effective boundary-approach ratio is

$$
R_t^{\mathrm{effective}}
=
\frac{\delta_t}{\tau_t^{\mathrm{usable}}}
$$



The key constraint is

$$
\tau_t^{\mathrm{usable}}
\leq
\tau_t^{\mathrm{estimated}}
$$



Insufficient observation must never increase usable thickness.

## 11.4 Status of this formula

This layer belongs to applied calculation. It adds no foundational principle.

- $Q_t$ does not measure the probability that something is true.
- $Q_t$ does not represent an LLM’s confidence.
- Increasing the sensor count alone cannot raise the coefficient.
- The calculation requires effective variables and couplings, measurement accuracy and time synchronization.
- Calibrate weights and deduction functions separately for each domain.

Never guess an unobserved value and substitute it into $\tau$. An observation margin may reduce thickness only under a Cause-Side domain rule fixed before evaluation with explicit evidence and units. Use CONFESSION when required structural information is unknown.

---

# 12. Why engineering systems often meet the requirements

Engineering systems lend themselves to the applied calculations because it is often possible to

- define the target boundary,
- obtain sensor readings with units,
- fix the sampling interval,
- control inputs,
- repeat tests,
- preserve history before and after failure,
- check plausibility against physical laws, and
- design a stopping mechanism into the system.

A reference form for thickness loss is

$$
\Delta\tau_t
=
F(
x_t,
\Delta x_t,
H_t,
u_t
)
$$



- $x_t$ denotes the current state.
- $\Delta x_t$ denotes the change or rate of change.
- $H_t$ denotes history.
- $u_t$ denotes control input.

Correlation alone cannot establish causation. Varying load, temperature or rotational speed separately in engineering tests can help isolate causal contributions.

---

# 13. Deductions from usable thickness in dynamic systems

Dynamic behavior alone does not imply thickness loss.

However, some nominal thickness must remain available to absorb rates of change, delays, changing couplings, prediction errors and residual action during stopping.

$$
\tau_t^{\mathrm{usable}}
=
\tau_t
-
M_{\mathrm{transition},t}
-
M_{\mathrm{delay},t}
-
M_{\mathrm{coupling},t}
-
M_{\mathrm{unknown},t}
$$

Define the rate of thickness loss as

$$
v_{\tau,t}
=
-\frac{\Delta\tau_t}{\Delta t}
$$



Estimate the time until the remaining thickness is exhausted as

$$
T_{\mathrm{remaining}}
=
\frac{h_t}{
\dot{\delta}_t+|\dot{\tau}_t|
}
$$



This auxiliary estimate requires $h_t$ to share units with $\delta_t$ and $\tau_t$. The rates $\dot{\delta}_t$ and $\dot{\tau}_t$ must have those units per unit time. Only when all terms are finite, $h_t>0$ and $\dot{\delta}_t+|\dot{\tau}_t|>0$ may the calculation return a finite $T_{\mathrm{remaining}}$. If the denominator is $0$, return no finite time. This estimate alone cannot classify the canonical state or grant execution authority.

With the same change, a thinner structure has less time before it reaches the boundary.

---

# 14. Brief overheating in GPUs and motors

Even a short excursion above a limit can cause substantial irreversible thickness loss in a GPU or motor.

## 14.1 Thermal damage integral

Model damage from excess temperature as

$$
D_T
=
\int_{t_0}^{t_1}
\Phi(
T(t)-T_{\mathrm{crit}}
)
\,dt
$$



A reference function is

$$
\Phi(z)=
\begin{cases}
0 & z\leq0 \\
\exp(\alpha z)-1 & z>0
\end{cases}
$$

This allows the damage rate to vary nonlinearly after the temperature exceeds the limit.

Update thickness as follows.

$$
\tau_{t+1}
=
\tau_t
-
k_TD_T
-
L_{\mathrm{shock}}
$$



- $D_T$ denotes cumulative damage from the magnitude and duration of excess temperature.
- $L_{\mathrm{shock}}$ denotes loss due to a steep temperature gradient.
- $k_T$ denotes a coefficient specific to the component.

If $z$ has units of temperature, the exponent $\alpha z$ must be dimensionless, so $\alpha$ has units of inverse temperature. In this reference form $\Phi$ is dimensionless, $D_T$ has units of time, $k_T$ has units of absorption thickness per unit time, and $L_{\mathrm{shock}}$ shares units with $\tau$. All quantities must be finite and nonnegative. For other unit systems, define the dimensional relationships in the Cause-Side domain rules before evaluation.

## 14.2 Components of thermal loss

$$
L_{\mathrm{thermal}}
=
L_{\mathrm{duration}}
+
L_{\mathrm{peak}}
+
L_{\mathrm{cycle}}
$$

- $L_{\mathrm{duration}}$ denotes loss due to sustained high temperature.
- $L_{\mathrm{peak}}$ denotes loss due to brief peaks.
- $L_{\mathrm{cycle}}$ denotes fatigue loss from repeated heating and cooling.

A return to normal temperature after overheating gives no grounds for assuming automatic recovery of thickness.

$$
T_{t+1}<T_{\mathrm{crit}}
\not\Rightarrow
\tau_{t+1}=\tau_{\mathrm{before}}
$$

---

# 15. Non-canonical Python prototype for design review

The following example translates the concepts discussed in the conversation into a program structure for design review only.

> [!CAUTION]
> This historical prototype preserves the design as it stood during the conversation. It incompletely implements R_irrev, the seven canonical classifications, separation of the target from individual channels, fixed post-rupture testimony and input exception classification. Never use it to authorize execution, demonstrate conformance or provide a safety mechanism.

```python
# File: nra_ide_dynamic_boundary_reference_26-0802-1733.py
# Timestamp: 2026-08-02 17:33 JST

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto
from math import isfinite
from typing import Final


class GateDecision(Enum):
    CONTINUE = auto()
    WARN = auto()
    HANDOFF = auto()
    FAIL_CLOSED = auto()


@dataclass(frozen=True)
class BoundaryConfig:
    warn_threshold: float
    handoff_threshold: float
    final_threshold: float = 1.0

    def __post_init__(self) -> None:
        values = (
            self.warn_threshold,
            self.handoff_threshold,
            self.final_threshold,
        )
        if not all(isfinite(value) for value in values):
            raise ValueError("Boundary thresholds must be finite.")

        if not (
            0.0 <= self.warn_threshold
            < self.handoff_threshold
            < self.final_threshold
        ):
            raise ValueError(
                "Required order: 0 <= warn < handoff < final."
            )


@dataclass(frozen=True)
class DynamicState:
    accumulated_deviation: float
    absorption_thickness: float
    max_next_deviation: float
    max_next_thickness_loss: float
    observation_margin: float = 0.0
    fail_closed_latched: bool = False

    def validate(self) -> None:
        values = (
            self.accumulated_deviation,
            self.absorption_thickness,
            self.max_next_deviation,
            self.max_next_thickness_loss,
            self.observation_margin,
        )

        if not all(isfinite(value) for value in values):
            raise ValueError("Non-finite state values are forbidden.")

        if self.accumulated_deviation < 0.0:
            raise ValueError("Accumulated deviation must be non-negative.")

        if self.absorption_thickness <= 0.0:
            raise ValueError("Absorption thickness must be positive.")

        if self.max_next_deviation < 0.0:
            raise ValueError("Maximum next deviation must be non-negative.")

        if self.max_next_thickness_loss < 0.0:
            raise ValueError(
                "Maximum next thickness loss must be non-negative."
            )

        if self.observation_margin < 0.0:
            raise ValueError("Observation margin must be non-negative.")


@dataclass(frozen=True)
class BoundaryMetrics:
    boundary_approach_ratio: float
    residual_thickness: float
    maximum_next_loss: float
    one_step_collapse_ratio: float


@dataclass(frozen=True)
class GateResult:
    decision: GateDecision
    metrics: BoundaryMetrics
    reason: str
    fail_closed_latched: bool


class DynamicBoundaryGate:
    def __init__(self, config: BoundaryConfig) -> None:
        self._config: Final[BoundaryConfig] = config

    def evaluate(self, state: DynamicState) -> GateResult:
        if state.fail_closed_latched:
            return self._latched_result(state)

        try:
            state.validate()
        except ValueError as exc:
            return self._invalid_state_result(state, str(exc))

        usable_thickness = (
            state.absorption_thickness
            - state.observation_margin
        )

        if not isfinite(usable_thickness) or usable_thickness <= 0.0:
            return self._invalid_state_result(
                state,
                "Usable thickness is missing, non-finite, or exhausted.",
            )

        ratio = state.accumulated_deviation / usable_thickness
        residual = usable_thickness - state.accumulated_deviation
        maximum_next_loss = (
            state.max_next_deviation
            + state.max_next_thickness_loss
        )

        if residual <= 0.0:
            collapse_ratio = float("inf")
        else:
            collapse_ratio = maximum_next_loss / residual

        metrics = BoundaryMetrics(
            boundary_approach_ratio=ratio,
            residual_thickness=residual,
            maximum_next_loss=maximum_next_loss,
            one_step_collapse_ratio=collapse_ratio,
        )

        if ratio >= self._config.final_threshold:
            return GateResult(
                decision=GateDecision.FAIL_CLOSED,
                metrics=metrics,
                reason="Final boundary reached or exceeded.",
                fail_closed_latched=True,
            )

        if collapse_ratio >= 1.0:
            return GateResult(
                decision=GateDecision.HANDOFF,
                metrics=metrics,
                reason=(
                    "The next permitted transition can exhaust "
                    "the residual thickness."
                ),
                fail_closed_latched=False,
            )

        if ratio >= self._config.handoff_threshold:
            return GateResult(
                decision=GateDecision.HANDOFF,
                metrics=metrics,
                reason="Autonomous execution authority boundary reached.",
                fail_closed_latched=False,
            )

        if ratio >= self._config.warn_threshold:
            return GateResult(
                decision=GateDecision.WARN,
                metrics=metrics,
                reason="Warning boundary reached.",
                fail_closed_latched=False,
            )

        return GateResult(
            decision=GateDecision.CONTINUE,
            metrics=metrics,
            reason="All declared dynamic boundary conditions satisfied.",
            fail_closed_latched=False,
        )

    def _latched_result(self, state: DynamicState) -> GateResult:
        metrics = BoundaryMetrics(
            boundary_approach_ratio=float("inf"),
            residual_thickness=0.0,
            maximum_next_loss=float("inf"),
            one_step_collapse_ratio=float("inf"),
        )
        return GateResult(
            decision=GateDecision.FAIL_CLOSED,
            metrics=metrics,
            reason="FAIL-CLOSED latch is already active.",
            fail_closed_latched=True,
        )

    def _invalid_state_result(
        self,
        state: DynamicState,
        reason: str,
    ) -> GateResult:
        metrics = BoundaryMetrics(
            boundary_approach_ratio=float("inf"),
            residual_thickness=0.0,
            maximum_next_loss=float("inf"),
            one_step_collapse_ratio=float("inf"),
        )
        return GateResult(
            decision=GateDecision.FAIL_CLOSED,
            metrics=metrics,
            reason=f"Invalid boundary state: {reason}",
            fail_closed_latched=True,
        )
```

## 15.1 Implementation cautions

The prototype groups invalid inputs, nonfinite values and $\tau\leq0$ under FAIL_CLOSED and sets the latch even for invalid input. This behavior conflicts with the current canon.

Current rules classify invalid, nonfinite and negative values as CONFESSION and $\tau=0$ as OUT_OF_DESCRIPTION_DOMAIN. Fail-Closed suppresses unauthorized autonomous processing in each case. It is an operating principle rather than a canonical state name. Invalid input alone must never set the irreversible latch.

Deductions for insufficient observation and evaluation of $J$ are auxiliary operations subject to predefined Cause-Side domain rules, finiteness, units and calibration evidence. For the canonical implementation use `nra-core/foundations/NRA-IDE_Architecture_public.py`.

Place real external actions downstream of the canonical gate. Sending email, changing files, operating machinery and other actions must wait for gate approval.

---

# 16. Proposed execution clauses for `llms.md`

```text
# File: llms_dynamic_boundary_contract_26-0802-1733.txt
# Timestamp: 2026-08-02 17:33 JST

BOUNDARY CONDITIONS ARE EXECUTION CONTRACTS,
NOT SEMANTIC GUIDELINES.

The agent MUST NOT reinterpret, approximate, soften,
optimize, summarize away, or override any declared boundary.

The agent MUST evaluate both:

1. the current boundary approach ratio R,
2. the maximum loss possible in the next permitted transition.

A state with R < 1.0 MUST NOT be treated as executable
when the next permitted transition can exhaust the residual thickness.

Missing, undefined, stale, non-finite, inferred,
or semantically substituted structural input MUST be classified
as CONFESSION. tau = 0 MUST be classified as
OUT_OF_DESCRIPTION_DOMAIN. The affected evaluation MUST apply
the Fail-Closed operational principle without replacing either
canonical classification.

Observation uncertainty MUST reduce usable absorption thickness.
It MUST NOT increase safety authority.

Once the irreversible latch is active, the agent MUST NOT clear
the latch, restore execution authority, or continue autonomous
Effect-Side actions by its own judgment. Structural testimony
and surviving observation, logging, and communication channels
MUST NOT be stopped solely by the Fail-Closed operational principle.
```

---

# 17. Consistency checks

## 17.1 Points consistent with the framework

The following ideas are consistent with NRA-IDE at the applied calculation layer.

- Assess both the current $R$ and the decrease in $\tau$.
- Make remaining thickness $h$ explicit.
- Use the single-transition collapse ratio $J$ as a candidate conservative condition for suppressing execution or handing off authority when a Cause-Side domain rule was fixed before evaluation.
- Work back from stopping delay and residual action to derive the irreversible region.
- Explain the medical example $0.7$ as an uncalibrated candidate boundary on authority. It expresses no degree of danger.
- Use provisional references before sampling irreversible change.
- Update thickness from measurements after sampling.
- Measure a finite set of effective variables and couplings.
- Deduct the unobserved portion from thickness.
- In engineering systems, calibrate with sensors, repeated tests and physical constraints.
- Treat brief overheating as nonlinear thermal damage.

## 17.2 What must remain outside the foundations

Never adopt any of the following as a foundational axiom.

- A universal medical value of $0.7$
- A particular formula for the observation proximity coefficient $Q$
- Weights $w_i,w_{ij}$
- The deduction coefficient for the unobserved portion $\kappa$
- Thermal damage coefficients $\alpha,k_T$
- The local earthquake damage function $\Phi$
- Application-specific sampling intervals

These belong to domain-specific applied calculation and calibration.

## 17.3 Quantities that remain undetermined

The following values require measurement methods or calibration data.

- Actual onset of irreversibility
- A specific medical value for $G_{\max}$
- The allowance for unobserved effects in natural systems
- Coupling weights
- Thermal damage coefficients for GPUs and motors
- Optimal sampling intervals for individual applications

Without supporting evidence, leave the values undetermined. Never fill them in by inference or use them for autonomous decisions.

---

# 18. Conclusion

A dynamic boundary in NRA-IDE involves more than comparing a current value with a threshold.

The canonical central formula remains

$$
R_t=\frac{\delta_t}{\tau_t}
$$

Applied calculations can use the following auxiliary quantities alongside canonical R.

$$
h_t\equiv M_{\tau,t}=\tau_t-\delta_t
$$

$$
J_t=
\frac{
\Delta\delta_{\max,t}
+
\Delta\tau_{\max,t}
}{
h_t
}
$$

Both $h_t$ and $J_t$ are domain-specific auxiliary quantities subject to finiteness, unit consistency and positive denominator conditions. Neither adds a third canonical IDE formula.

Even when $R_t<1.0$, the condition

$$
J_t\geq1
$$

means the next transition can reach the boundary. With a Cause-Side domain rule fixed in advance, $J_t\geq1$ is a candidate conservative condition for suppressing execution or handing authority to a human. It cannot by itself classify a canonical state.

Derive the irreversible region separately for each application using the following comparison in place of a fixed warning band.

> Compare remaining thickness with the unavoidable increase in deviation and loss of thickness before stopping is complete.



A complete inventory of the world is unnecessary. Measure a finite set of effective variables and couplings sufficient for the decision. Deduct an allowance for unobserved effects from usable thickness without assuming they are safe.

Measurement, repeatable testing and physical constraints make this approach particularly applicable to engineering. In medicine and natural systems, distinguish provisional values before sampling irreversible change from dynamic updates based on subsequent observations.

This treatment moves beyond the linear account in which danger simply increases gradually. The boundary becomes a nonlinear, irreversible execution contract.

> When a system has already lost thickness, the very next transition may consume all the thickness that remains.
