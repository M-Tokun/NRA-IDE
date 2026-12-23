---
id: GUIDE-EXTENDED-FORMULA-SYSTEM-EN
kind: explanatory-reference
created: 2026-11-17
author: M-Tokuni
status: Non-canonical explanatory reference based on AXIOMS v2.5, FORMULA v2.2 and the draft dictionary v1.0. Checked with exact rational arithmetic.
title: "NRA-IDE Explanatory Extended Formula System — Two Representations of Boundaries and History"
related:
  - DICT-FORMULA-GRAMMAR-FIVE-RULES
  - DRAFT-OPEN-SYSTEM-R-DECOMPOSITION-20261116
  - DRAFT-BOUNDARY-MARGIN-BALANCE-20261117
---

# NRA-IDE Explanatory Extended Formula System — Two Representations of Boundaries and History

> **Scope.** This [translation of the Japanese reference](./NRA-IDE_説明用拡張式体系.md) follows [AXIOMS](../../theory/AXIOMS.md) v2.5, [FORMULA](../../FORMULA.md) v2.2, the [bilingual derivation](../../theory/NRA-IDE_Primary_Formula_Derivation_Bilingual.md) v1.1 and the [Japanese dictionary](../../dictionary/NRA-IDE_Dictionary_JP.md). It brings together two companion drafts, one on the [dimensionless ratio](./Decomposing_the_Boundary_Approach_Ratio_Draft_2026-11-16_EN.md) $R_n$ and one on the [threshold margin](./境界余白の収支による説明用拡張式_2026-11-17.md) in units of $u$, denoted by $m_{\theta,n}$.
> The [five rules of formula layout](../../dictionary/NRA-IDE数式配置の5大鉄則（式の文法）.md) govern transposition, common denominators, signs and nesting. The Nomological Ring Axiom, Primary and Secondary Formulas, canonical states, thresholds and irreversible latch remain unchanged.

---

## 1. Overview of the four layers, two coordinate systems and four time frames

The basic formula $R_n = \delta_n/\tau_n$ is deliberately compact. Explaining the components, changes over time, remaining margin, boundary crossings, historical latch and handling of unknowns through that formula alone would require extensive commentary. The **four-layer diagram** and **comparison table** show what each equation contributes.

```mermaid
flowchart TD
    subgraph L1["Layer 1 — Observing actual transitions and checking prerequisites (definition notes, 2026-11-12)"]
        EV["Observation Ev_n of an actual event (structural transition)"] --> GATE["Stage 0 — Sequential validity and observation checks<br/>Ledger for History_n, remainders ξ and entropy_export, and unknowns"]
        GATE -- "Declaration changes from Decl_j to Decl_{j+1}" --> SW["Record the switch and archive it<br/>Do not compare R or m_θ across declarations"]
        GATE -- "Unknown required item, unit or source, or invalid value" --> CONF["CONFESSION<br/>Stop before the Primary Formula. Never fill gaps with zero."]
        GATE -- "Missing channel observation" --> NOOBS["NOT_OBSERVABLE<br/>Record the reason and time of the last valid observation"]
        GATE -- "τ_n = 0" --> OOD["OUT_OF_DESCRIPTION_DOMAIN<br/>Leave R undefined. Never substitute ∞.<br/>End evaluation j and append to Archive."]
        GATE -- "Insufficient observations for q, p or Δτ" --> PART["Compute totals only and list uncomputed components<br/>Never substitute zero"]
        GATE -- "q_n < 0 / Δp_n < 0 / Δλ < 0" --> MISFIT["Declaration Misfit<br/>Stop under Decl_j and reassess σ / Alloc on the Cause-Side"]
    end

    subgraph L2["Layer 2 — Physical state of the target structure (FORMULA.md §0.5)"]
        GATE -- "Confirmed δ_n >= 0, τ_n > 0 (certainty 50)" --> PHYS["Numerator — accumulated deviation δ_n = q_n + p_n (unit u)<br/>Denominator — effective thickness τ_n = Comp_τ((1 - λ^[e]_n)τ^[e]_0) (unit u)<br/>Thickness change Δτ_n = Δτ^deg_n (<= 0) + Δτ^comp_n"]
    end

    subgraph L3["Layer 3 — Dual representations combining the drafts of 2026-11-16 and 2026-11-17"]
        PHYS --> EQ1["1. Current position, reversible and residual parts<br/>1A (dimensionless ratio) R_n = R_rev,n + R_res,n<br/>1B and 1C (margin in u) m_θ,n = θτ_n - δ_n,  θτ_n - p_n = m_θ,n + q_n"]
        EQ1 --> EQ2["2. Four paths in one update (n-1→n)<br/>2A — Four paths for R_n - R_{n-1}<br/>2B — Four contributions to m_θ,n - m_θ,n-1"]
        EQ2 --> EQ3["3. Cumulative balance from baseline (n=0) in u<br/>m_θ,n = m_θ,0 - ΣΔq_j - ΣΔp_j + θΣΔτ^deg_j + θΣΔτ^comp_j"]
        EQ3 --> EQ4["4. Boundary condition for the next event (n→n+1)<br/>R_{n+1} >= θ ⇔ m_θ,n <= Δδ_{n+1} - θΔτ_{n+1}"]
    end

    subgraph L4["Layer 4 — Irreversible latch, canonical states and coupled structures (derivation, stages 5–7)"]
        EQ1 & EQ4 --> EQ5["5. Separate instantaneous Class(R_n) from irreversible latch l_n<br/>l_n = l_{n-1} ∨ 1{m_{R_irrev, n} <= 0}<br/>State_n = Class(R_n) (l_n=0) / max(Class(R_n), IRREVERSIBLE_TRANSITION) (l_n=1)"]
    end

    classDef default stroke-width:3px;
    linkStyle default stroke-width:3px;
    style L1 stroke-width:3px
    style L2 stroke-width:3px
    style L3 stroke-width:3px
    style L4 stroke-width:3px
```

| Question and time frame | Dimensionless ratio (position in $R_n$ space) | Margin in units of $u$ (balance in $m_{\theta,n}$ space relative to $\theta$) |
|---|---|---|
| **0. Can the calculation proceed?** | Stage 0 checks and ledger distinguish `CONFESSION`, `NOT_OBSERVABLE` and `OUT_OF_DESCRIPTION_DOMAIN`. | Same checks, including identity of the evaluation declaration $\mathsf{Decl}_j$. |
| **1. Where are we now ($n$), and where would we stand with the reversible component set to zero?** | **1A** $R_n = R_{\mathrm{rev},n} + R_{\mathrm{res},n}$ | **1B and 1C** $m_{\theta,n} = \theta\tau_n - \delta_n$ and $\theta\tau_n - p_n = m_{\theta,n} + q_n$ |
| **2. What changed in the last update ($n-1 \to n$)?** | **2A** Four paths for $R_n - R_{n-1}$ (Nov 16 draft, Eq. 3) | **2B** Four contributions to $m_{\theta,n} - m_{\theta,n-1}$ (Nov 17 draft, Eq. 9) |
| **3. What has accumulated since baseline ($0 \to n$)?** | Keep the sequence of ratios because the denominator $\tau_j$ changes. | **3** Sum four contributions from the initial margin $m_{\theta,0}$. They add exactly in units of $u$. |
| **4. When will the next event reach the boundary ($n \to n+1$)?** | $R_{n+1} \ge \theta$ | **4** $m_{\theta,n} \le \Delta\delta_{n+1} - \theta\Delta\tau_{n+1}$ |
| **5. Why do restrictions persist after the margin becomes positive again?** | **5** Instantaneous classification $\mathrm{Class}(R_n)$ and the irreversible latch $\ell_n = \ell_{n-1} \lor \mathbf{1}\{m_{R_{\mathrm{irrev}},n} \le 0\}$ determine the canonical state $\mathsf{State}_n$. | The latch retains the crossing history. |

---

## 2. Extended formulas consistent with NRA-IDE

### 2.0 Assumptions and difference convention throughout
- Within a single evaluation declaration $\mathsf{Decl}_j$, index structural updates by $n$, with $n=1,2,\dots$ and baseline $n=0$ at the start of evaluation.
- Every $\Delta$ denotes a **backward difference** $\Delta x_n = x_n - x_{n-1}$ (current value $-$ previous value), following the [dictionary](../../dictionary/NRA-IDE_Dictionary_JP.md) §2.4. An increase is positive ($>0$) and a decrease negative ($<0$).

---

### 2.1 Stage 0. Check whether calculation and observation are possible, and record remainders and unknowns separately

Observation provides an indirect record $\mathrm{Ev}_n$ of an actual event (a structural transition). Keep physical state, evaluation state, path history, remainders and unknowns in separate **named ledger fields**. These fields extend the [decision-sufficient state](../../dictionary/NRA-IDE_Dictionary_JP.md#decision-sufficient-state) $Z_n$.

```text
Ledger fields at update n
  - declaration_id          : Decl_j fixes reference state, rupture mode, unit u, σ, Alloc, Comp_τ, thresholds and suppression rule Suppress_j
  - event_history           : History_n = History_{n-1} ⊕ Ev_n (append only, preserving order and form)
  - target_physical_state   : Phys_n = (q_n, p_n, (λ^[e]_n)_{e ∈ Active_n})
  - evaluation_state        : irreversible latch l_n = irreversible_latched
  - uncarried_remainder     : entropy_export excluded from carryover at discrete transitions (AXIOMS §4.5) and supplementary formula remainder ξ_n (FORMULA §5)
  - required_unknowns       : required but unconfirmed items (certainty < 50). Never substitute zero or inferred values.
  - declared_out_of_scope   : items expressly excluded by the evaluation declaration
```

At each update $n$, run these checks from top to bottom before substituting values into formulas. **Each numbered test has one condition and one destination.**

```text
10 Check that target, unit, evaluation declaration Decl_j and fixed threshold θ correspond.
11 IF the declarations differ (Decl_j != Decl_{j-1}): GOTO 90
20 IF target, unit, source, time or required domain rule is unidentified: GOTO 91
30 IF a known input is invalid, nonfinite or negative (δ < 0 or τ < 0): GOTO 91
35 IF confirmed values give q_n < 0, Δp_n < 0 or Δλ^[e]_n < 0 (e ∈ Active_{n-1}): GOTO 94
40 IF a required observation channel provides no value: GOTO 92
50 IF effective thickness is zero (τ_n = 0): GOTO 93
60 With confirmed δ_n >= 0, τ_n > 0 (certainty 50), compute totals R_n and m_θ,n (1B) and evaluate Eq. 5.
70 IF observations of q_n, p_n, Δτ^deg_n or Δτ^comp_n are insufficient: GOTO 80
75 Apply the rules fixed in advance to compute the breakdowns in 1A, 1C and 2–4. GOTO 81
80 List totals, available components, uncomputed components, sources and history together. Never fill uncomputed components with zero.
81 Preserve canonical states, latch, testimony and authority controls. GOTO 99
90 Record a declaration switch (Decl_j → Decl_{j+1}). Do not compare or subtract R or m_θ across the switch. END
91 Output CONFESSION. Stop affected calculations, retain latch l and leave missing values uninferred. END
92 Record NOT_OBSERVABLE, the reason and the last valid observation time. Never assume zero, stability or safety. END
93 Output OUT_OF_DESCRIPTION_DOMAIN. Leave R undefined. Never substitute ∞ or RUPTURE_BOUNDARY. End evaluation j and append to Archive via Eq. (5.2) (derivation, stage 6). Retain latch l. END
94 Record the values in the ledger under Declaration Misfit (the declared σ or Alloc does not fit the target, FORMULA §0.5.3). Stop calculation under Decl_j. Determine new σ and Alloc from Cause-Side measurements only, never from R or a canonical state. An external decision-maker distinguishes data errors (30) from a misfit of the declared rule (35). If the declaration changes, start a new evaluation under Decl_{j+1} via Eq. (5.2). END
99 END
```

Step 20 concerns only identification of the target, unit, source, time and domain rules. If only the observed value is unavailable, proceed to 40 and keep the item in `required_unknowns`.

Steps 90–94 are one-way branches. Each ends at its own endpoint without returning to the original path. Each branch specifies where to retain unknowns or a Declaration Misfit.

---

### 2.2 Equation 1. Current position as a dimensionless ratio $R_n$ and a threshold margin in units of $u$, denoted by $m_{\theta,n}$

Take the definitions in `FORMULA.md` §0.5,
$\delta_n = q_n + p_n\ (q_n, p_n \ge 0)$ and
$\tau_n = \mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_n}\bigr)\ (\tau^{[e]}_n = (1-\lambda^{[e]}_n)\tau^{[e]}_0)$
and fix the threshold $\theta \in \{R_{\mathrm{warn}}, R_{\mathrm{handoff}}, R_{\mathrm{irrev}}, 1.0\}$. The following identities hold.

$$
\boxed{
\begin{aligned}
\text{1A. Reversible and residual parts of the boundary-approach ratio (dimensionless)}\quad
R_n &= \frac{\delta_n}{\tau_n}
= \underbrace{\frac{q_n}{\tau_n}}_{R_{\mathrm{rev},n}\text{ (reversible part)}}
+ \underbrace{\frac{p_n}{\tau_n}}_{R_{\mathrm{res},n}\text{ (residual part)}} \\[8pt]
\text{1B. Threshold margin (unit }u\text{)}\quad
m_{\theta,n} &= \theta\tau_n - \delta_n = \theta\tau_n - q_n - p_n \\[6pt]
\text{1C. Fixed comparison with zero reversible component (unit }u\text{)}\quad
\theta\tau_n - p_n &= m_{\theta,n} + q_n
\end{aligned}
}
\tag{1}
$$

- **What Eq. (1) tells us**
  - Since $\tau_n > 0$, we have $m_{\theta,n} > 0 \iff R_n < \theta$, $m_{\theta,n} = 0 \iff R_n = \theta$ and $m_{\theta,n} < 0 \iff R_n > \theta$. For $\theta = 1.0$, the margin equals the remaining absorption margin $m_{1.0,n} = \tau_n - \delta_n = M_\tau$.
  - If a condition temporarily narrows the receiving width and the width recovers when the condition ends, record the temporary reversible component ($q^{\mathrm{temp}}_n \ge 0$, `FORMULA.md` §0.5.3) without deducting it from effective thickness $\tau_n$. Allocate it to action $a_n$ and include it in $q_n$.
  - During evaluation, $p_n$ never decreases. Only adding a structural element can increase $\tau_n$. Without an addition, the residual part of the ratio $R_{\mathrm{res},n}$ cannot fall. Nor can the margin $\theta\tau_n - p_n$ grow in the comparison that sets the reversible component to zero.

---

### 2.3 Equation 2. Four paths in one update ($n-1 \to n$) in both representations

From step $n-1$ to $n$, split the change in effective thickness $\Delta\tau_n = \tau_n - \tau_{n-1}$ into two parts. Hold the old composition $\mathsf{Active}_{n-1}$ fixed to obtain the change due to degradation $\Delta\tau^{\mathrm{deg}}_n$. Updating the composition accounts for the remaining change $\Delta\tau^{\mathrm{comp}}_n$.

$$
\Delta\tau^{\mathrm{deg}}_n = \mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_{n-1}}\bigr) - \tau_{n-1} \le 0,
\qquad
\Delta\tau^{\mathrm{comp}}_n = \tau_n - \mathrm{Comp}_\tau\bigl((\tau^{[e]}_n)_{e\in\mathsf{Active}_{n-1}}\bigr)
\tag{2.0}
$$

For an element removed at update $n$, namely $e \in \mathsf{Active}_{n-1}\setminus\mathsf{Active}_n$, use its thickness at that update $\tau^{[e]}_n = (1-\lambda^{[e]}_n)\tau^{[e]}_0$ in the intermediate term. The value $\lambda^{[e]}_n = \lambda^{[e]}_{n-1} + \Delta\lambda^{[e]}_n$ includes damage sustained during the update. Planned removal itself contributes nothing to $\Delta\lambda$ (`FORMULA.md` §§0.5.3–0.5.4). Record the removal and $\tau^{[e]}_n$ in $\mathsf{History}_n$. This assigns degradation to $\Delta\tau^{\mathrm{deg}}_n$ and removal to $\Delta\tau^{\mathrm{comp}}_n$. If the value at removal cannot be observed, go to Stage 0, step 40 (`NOT_OBSERVABLE`).

> **Example.** Let $\mathrm{Comp}_\tau$ be addition. Start with $\tau^{[0]}_{n-1}=9,\ \tau^{[1]}_{n-1}=3$, giving $\tau_{n-1}=12$. At update $n$, element 0 degrades to $\tau^{[0]}_n=8$ and element 1 is removed without further damage ($\tau^{[1]}_n=3$). The intermediate term is $=8+3=11$. The two changes are $\Delta\tau^{\mathrm{deg}}_n=11-12=-1$ and $\Delta\tau^{\mathrm{comp}}_n=8-11=-3$.

When $\tau_{n-1} > 0$ and $\tau_n > 0$, both the difference in the dimensionless ratio (2A) and the difference in the threshold margin in units of $u$ (2B) hold simultaneously.

$$
\boxed{
\begin{aligned}
\text{2A. Four paths for the increment in the boundary-approach ratio (dimensionless)}\\
R_n - R_{n-1}
&= \underbrace{\frac{\Delta q_n}{\tau_n}}_{\text{① Action Penetration Term}}
+ \underbrace{\frac{\Delta p_n}{\tau_n}}_{\text{② Residual Penetration Term }(\ge 0)}
+ \underbrace{R_{n-1}\frac{-\Delta\tau^{\mathrm{deg}}_n}{\tau_n}}_{\text{③ Degradation Contraction Term }(\ge 0)}
+ \underbrace{\left(-R_{n-1}\frac{\Delta\tau^{\mathrm{comp}}_n}{\tau_n}\right)}_{\text{④ Composition Term}} \\[10pt]
\text{2B. Four contributions to the change in threshold margin (unit }u\text{)}\\
m_{\theta,n} - m_{\theta,n-1}
&= \underbrace{-\Delta q_n}_{\text{① Change in reversible component}}
  \underbrace{-\Delta p_n}_{\text{② Residual increment }(\le 0)}
  \underbrace{+\theta\Delta\tau^{\mathrm{deg}}_n}_{\text{③ Thickness change under old composition }(\le 0)}
  \underbrace{+\theta\Delta\tau^{\mathrm{comp}}_n}_{\text{④ Composition update}}
\end{aligned}
}
\tag{2}
$$

- **What Eq. (2) tells us**
  - Suppose an idle, unloaded structure ($\delta_{n-1}=0 \iff R_{n-1}=0$) undergoes degradation alone ($\Delta\tau^{\mathrm{deg}}_n < 0$). The degradation contraction term ③ in 2A is $0$. In 2B, contribution ③ shows the loss of margin directly as $+\theta\Delta\tau^{\mathrm{deg}}_n < 0$. The ratio stays constant while the margin in units of $u$ shrinks.
  - If the structure already carries deviation ($\delta_{n-1}>0$), loss of thickness reduces the margin linearly in 2B. At the same time, degradation contraction term ③ in 2A raises the ratio $R_n$ nonlinearly.

---

### 2.4 Equation 3. Cumulative balance from baseline ($n=0$) in units of $u$

Keep the evaluation declaration and threshold $\theta$ fixed and sum 2B from $j=1$ through $n$.

$$
\boxed{
m_{\theta,n}
= m_{\theta,0}
- \sum_{j=1}^{n}\Delta q_j
- \sum_{j=1}^{n}\Delta p_j
+ \theta\sum_{j=1}^{n}\Delta\tau^{\mathrm{deg}}_j
+ \theta\sum_{j=1}^{n}\Delta\tau^{\mathrm{comp}}_j
}
\tag{3}
$$

- **What Eq. (3) tells us**
  - Keep the baseline fixed at the start of evaluation ($n=0$). The ledger then shows how much of the initial margin $m_{\theta,0} = \theta\tau_0 - \delta_0$ was permanently consumed by cumulative residual deviation $\sum_{j=1}^n \Delta p_j \ge 0$ and cumulative degradation loss $-\theta\sum_{j=1}^n \Delta\tau^{\mathrm{deg}}_j \ge 0$, and how much was replenished by adding structural elements $\theta\sum_{j=1}^n \Delta\tau^{\mathrm{comp}}_j$. It preserves the full balance in units of $u$.
  - **Validity condition.** Equation 3 requires every update $j=1,\dots,n$ to pass step 75 of Stage 0. If an interval includes a missed step, for example because of `NOT_OBSERVABLE` or insufficient observations of components, terms such as $\Delta q_j$ are undetermined. Mark the breakdown for that interval as uncomputed and calculate $m_{\theta,n}$ directly from 1B, $m_{\theta,n}=\theta\tau_n-\delta_n$. Retain intermediate updates even when the endpoint difference is available (Rule 5).

---

### 2.5 Equation 4. Condition for reaching the boundary at the next event ($n \to n+1$)

Given $\tau_{n+1} > 0$ at the next update, the following condition is necessary and sufficient for reaching or exceeding threshold $\theta$.

$$
\boxed{
R_{n+1} \ge \theta
\iff
m_{\theta,n+1} \le 0
\iff
m_{\theta,n} \le \Delta\delta_{n+1} - \theta\Delta\tau_{n+1}
\iff
m_{\theta,n} \le \Delta q_{n+1} + \Delta p_{n+1} - \theta\Delta\tau^{\mathrm{deg}}_{n+1} - \theta\Delta\tau^{\mathrm{comp}}_{n+1}
}
\tag{4}
$$

- **What Eq. (4) tells us**
  - The left side is the confirmed current margin $m_{\theta,n}$. The right side adds the increase in deviation $\Delta\delta_{n+1}$ to the decrease in thickness $-\Delta\tau_{n+1}$ weighted by $\theta$. The boundary $\theta$ is reached exactly when the left side is no greater than the right. This equivalence makes no prediction about the timing or size of the next event.
  - **Orientation.** The November 17 draft writes the condition as $\Delta\delta_{n+1}-\theta\Delta\tau_{n+1}\ge m_{\theta,n}$. Rule 1 places the current balance on the left here. The two forms are equivalent. The draft remains unchanged.

---

### 2.6 Equation 5. Instantaneous classification $\mathrm{Class}(R_n)$ and irreversible latch $\ell_n$ determine canonical state $\mathsf{State}_n$ (derivation, stages 5–7)

Keep the current ratio and margin separate from the history of past crossings recorded by the irreversible latch $\ell_n$.

$$
\ell_n = \ell_{n-1} \lor \mathbf{1}\{R_n \ge R_{\mathrm{irrev}}\}
= \ell_{n-1} \lor \mathbf{1}\{m_{R_{\mathrm{irrev}},n} \le 0\}
\tag{5.0}
$$

For instantaneous classification $\mathrm{Class}(R_n) \in \{\mathtt{PERMIT},\ \mathtt{BOUNDARY\_WARNING},\ \mathtt{HANDOFF\_REQUIRED},\ \mathtt{IRREVERSIBLE\_TRANSITION},\ \mathtt{RUPTURE\_BOUNDARY}\}$, use the ordering
$\mathtt{PERMIT} < \mathtt{BOUNDARY\_WARNING} < \mathtt{HANDOFF\_REQUIRED} < \mathtt{IRREVERSIBLE\_TRANSITION} < \mathtt{RUPTURE\_BOUNDARY}$
to determine the canonical state $\mathsf{State}_n$ as follows.

$$
\boxed{
\mathsf{State}_n =
\begin{cases}
\mathrm{Class}(R_n) & (\ell_n = 0) \\[4pt]
\max\bigl(\mathrm{Class}(R_n),\ \mathtt{IRREVERSIBLE\_TRANSITION}\bigr) & (\ell_n = 1)
\end{cases}
}
\tag{5.1}
$$

#### Applying the rules to phase transitions, bridges and dams, and the physical constraints on economic activity

1. **Phase transitions (ice $\to$ water $\to$ water vapor), derivation, Part 3, stage 6**
   In phase $j$, for example under a declaration $\mathsf{Decl}_j$ for maintaining the solid structure of ice, reaching $\mathsf{State}_n = \mathtt{RUPTURE\_BOUNDARY}$ ($m_{1.0,n} \le 0$, the melting boundary) ends evaluation $j$. Append the following record to the archive.
   $$
   \mathsf{Archive} \leftarrow \mathsf{Archive} \oplus \bigl(\mathsf{Decl}_j,\ \mathsf{History}^{(j)},\ Z^{(j)}_{\mathrm{final}}\bigr),
   \qquad
   \mathsf{Decl}_j \longrightarrow \mathsf{Decl}_{j+1}
   \tag{5.2}
   $$
   Then update $\mathrm{Phase}$ to the next phase (water). Use fresh Cause-Side measurements to establish the declared thickness $\tau^{(j+1)}_0$ and begin a new evaluation under $\mathsf{Decl}_{j+1}$. If the latch was set in evaluation $j$, preserve that fact in $\mathsf{Archive}$ and record it in $\mathsf{Decl}_{j+1}$ as a latch in the preceding evaluation. Across evaluations $j$ and $j+1$, never compare values of $R$. For `OUT_OF_DESCRIPTION_DOMAIN` ($\tau_n=0$) or a declaration change (including one at Stage 0, step 94), also end evaluation $j$ and make the same record.

2. **Bridge rupture and dam failure due to degradation**
   - **Bridge under live loads, fatigue and salt corrosion.** Even as the reversible component tends to zero after a vehicle passes ($q_n \to 0$), two quantities continue to reveal accumulated plastic deformation and loss of cross section. In 1A, the residual part of the ratio $R_{\mathrm{res},n} = p_n/\tau_n$ rises. In 1C, the margin $\theta\tau_n - p_n$ calculated with the reversible component set to zero decreases.
   - **Dam degradation during drought followed by storage during heavy rain.** Even with no water pressure action in the dry season, $q_{n-1} = 0$ ($\delta_{n-1}=0 \implies R_{n-1}=0$), degradation of the dam body $\Delta\tau^{\mathrm{deg}}_n < 0$ contributes $+\theta\Delta\tau^{\mathrm{deg}}_n < 0$ in 2B. This directly reduces the threshold margin $m_{\theta,n}$ and can signal a loss of receiving width before heavy rain arrives.

3. **Constraints on prioritizing short-term Effect-Side profit over physical Cause-Side resources, personnel and equipment (AXIOMS §§12 and 14)**
   For each underlying physical structure $i \in \{1,\dots,K\}$ (resources, personnel, equipment or environment), adding short-term accounting profit on the Effect-Side to the physical margin $m^{(i)}_{\theta,n}$ to offset a loss is prohibited as reverse derivation A. Autonomous processing requires every structure $i$ to have no required unknowns, a state below the handoff threshold and an inactive suppression rule $\mathsf{Suppress}^{(i)}_n$ fixed before evaluation. At `BOUNDARY_WARNING`, issue a warning and provide structural testimony (`AXIOMS.md` §§10.2 and 12).
   $$
   \mathsf{AutonomousPermit}_n
   = \prod_{i=1}^{K}
     \mathbf{1}\Bigl\{
       \mathrm{required\_unknowns}^{(i)}_n = \text{empty}
       \ \land\ \mathsf{State}^{(i)}_n \in \bigl\{\mathtt{PERMIT},\ \mathtt{BOUNDARY\_WARNING}\bigr\}
       \ \land\ \lnot\mathsf{Suppress}^{(i)}_n
     \Bigr\} \in \{0, 1\}
   \tag{5.3}
   $$
   If even one structure $i$ has $\mathsf{State}^{(i)}_n \in \{\mathtt{HANDOFF\_REQUIRED}, \mathtt{IRREVERSIBLE\_TRANSITION}, \mathtt{RUPTURE\_BOUNDARY}\}$ (or `CONFESSION` or `OUT_OF_DESCRIPTION_DOMAIN`), or if the suppression rule $\mathsf{Suppress}^{(i)}_n$ applies, then $\mathsf{AutonomousPermit}_n = 0$. Regardless of short-term profit, the Fail-Closed principle in `AXIOMS.md` §12 stops autonomous judgment, autonomous operation, free generation, completion by analogy and recovery proposals. Structural testimony continues.

   **One-way rule.** Detailed rules such as $\mathsf{Suppress}_j$ may impose additional restrictions under Fail-Closed. They cannot lift or relax restrictions imposed by the canon.

---

## 3. Review findings, resolutions and exact rational checks

The original review examined the first draft from two perspectives and then considered the document as a whole. The table records how this version resolved all seven findings (S-01 to S-07).

| ID | Rating | Initial issue | Resolution | Status |
|---|---|---|---|---|
| **S-01** | Retained | Handoff state named `PRE_BOUNDARY_HANDOFF` | Adopted `HANDOFF_REQUIRED` throughout, following `AXIOMS.md` §11.1, `axioms.json`, the [state dictionary](../../dictionary/NRA-IDE_Dictionary_JP.md#^target-state) and the reference implementation. | Resolved |
| **S-02** | Retained | Introduced uppercase counterparts to $q_n, p_n$, namely $Q_n, P_n, T_n$, violating the rule against distinctions by case | Removed the uppercase abbreviations. Equation 3 uses explicit sums such as $\sum_{j=1}^n \Delta q_j$. | Resolved |
| **S-03** | Retained | Labeled $\theta\tau_n-p_n$ as a `floor`, reversing its meaning, and introduced a separate latch $b_n$ | Used $\theta\tau_n - p_n = m_{\theta,n} + q_n$ from Eq. (13) of the November 17 draft and adopted $\mathrm{Class}(R_n)$ and $\ell_n$ from stage 5 of the derivation. | Resolved |
| **S-04** | Retained | Direct subtraction of $-\rho_{\mathrm{safety}}(\epsilon^{\mathrm{noise}}_n)$ in the margin balance caused a symbol conflict with $\rho$ and broke the identity | Preserved the exact identity and separated the remainder $\xi$, `entropy_export` and unknowns into Stage 0 ledger fields. | Resolved |
| **S-05** | Retained | Parallel braces obscured the gate sequence and partly reversed `NOT_OBSERVABLE` and `CONFESSION` | Adopted sequential steps 10–99 in Stage 0, following §8 of the November 17 draft. Its steps 50 and 51 correspond to 30 and 50 here. Added steps 35 and 94 for Declaration Misfit. | Resolved |
| **S-06** | Downgraded | Phase switches used superscript notation $\mathsf{Decl}^{(\mathrm{Ice})}$ | Adopted the canonical notation from Part 3, stage 6 of the derivation ($\mathsf{Decl}_j \to \mathsf{Decl}_{j+1}$ and append to $\mathsf{Archive}$). | Resolved |
| **S-07** | Downgraded | Used $^{(v)}$ for multiple structures and listed `FAIL_CLOSED` as a state | Used the dictionary §4.1 index $^{(i)}$ for other structures and distinguished canonical state $\mathsf{State}^{(i)}_n$ from the Fail-Closed operating principle. | Resolved |

### Recorded verification results
- [open_system_R_decomposition_check_20261116.py](./open_system_R_decomposition_check_20261116.py) confirmed all identities exactly over the rationals (`OK`).
- [boundary_margin_balance_check_20261117.py](./boundary_margin_balance_check_20261117.py) originally passed all 16,525 checks across 18 groups (`all_passed: true`). Consolidation of two source records into one in commit `17f457e` reduced the number of source checks from 13 to 12. This brought the total to 16,524. The default public run now covers 16,523 checks across 18 groups. All 16,512 mathematical and conditional checks and all 11 integrity checks on Git-tracked sources must pass. The `--local-only` option checks only the local list of pending approvals. This separate check has no effect on the public count or outcome.
- [extended_formula_system_check_20261118.py](./extended_formula_system_check_20261118.py) used `fractions.Fraction` to check 1B, 1C, 2A, 2B, 3 and 4, including the identity linking 2A and 2B, the removal example in Eq. (2.0) and the boundary behavior of degradation under zero load. All 42,372 checks passed (`all_passed: true`). These synthetic data test algebraic consistency only. Physical validity remains untested.

---

## References

- [Five rules of formula layout (Japanese)](../../dictionary/NRA-IDE数式配置の5大鉄則（式の文法）.md)
- [theory/AXIOMS.md](../../theory/AXIOMS.md) (v2.5) / [theory/axioms.json](../../theory/axioms.json) (v2.5)
- [FORMULA.md](../../FORMULA.md) (v2.2)
- [theory/NRA-IDE_Primary_Formula_Derivation_Bilingual.md](../../theory/NRA-IDE_Primary_Formula_Derivation_Bilingual.md) (v1.1)
- [dictionary/NRA-IDE_Dictionary_JP.md](../../dictionary/NRA-IDE_Dictionary_JP.md) / [dictionary/NRA-IDE_Dictionary_EN.md](../../dictionary/NRA-IDE_Dictionary_EN.md)
- [Decomposing the Boundary-Approach Ratio](./Decomposing_the_Boundary_Approach_Ratio_Draft_2026-11-16_EN.md)
- [Extended formula for the boundary margin balance (Japanese)](./境界余白の収支による説明用拡張式_2026-11-17.md)
