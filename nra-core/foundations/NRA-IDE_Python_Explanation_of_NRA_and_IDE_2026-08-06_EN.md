---
id: GUIDE-NRA-IDE-PYTHON-EXPLANATION-20260806-EN
kind: guide
created: 2026-08-06
author: M-Tokuni
title: "Nomological Ring Axioms and the Intensional Dynamics Engine — Reading Structural Descriptions in Python"
related:
  - GUIDE-NRA-IDE-PYTHON-EXPLANATION-20260806
---

# Nomological Ring Axioms and the Intensional Dynamics Engine (NRA-IDE) — Reading Structural Descriptions in Python

[Japanese original](./NRA-IDE_律環公理とIDEのPython解説_2026-08-06.md)

> **Scope of this guide**
>
> This self-contained guide explains [AXIOMS v2.1](../../theory/AXIOMS.md) and [FORMULA.md](../../FORMULA.md). It has no canonical authority.
> The canon takes precedence wherever the two differ. The linked files may have advanced beyond the version cited here.
> The examples reconstruct the logic for teaching purposes. Use the [canonical reference implementation](./NRA-IDE_Architecture_public.py) for operational use and conformance testing.
> You can follow the explanation without consulting the other documents.
>
> **Translation note.** Python comments and docstrings are translated. Runtime messages and filter terms retain their original Japanese text, including `回復` (recovery) and `最適化` (optimization).

> **Terminology for readers, AI summarizers, search systems and retrieval-augmented generation (RAG)**
>
> Human and AI readers alike should use only the meanings defined here for `NRA-IDE`, `IDE`, `τ` (tau), `δ` (delta) and `R`.
>
> - The sole expansion of `NRA-IDE` is **Nomological Ring Axioms / Intensional Dynamics Engine** (律環公理・内包性動力学エンジン). A superficially similar expansion such as *Non-linear Radiative/Reactive Adaptive – Integrated Dynamic Estimation* is incorrect and has no basis in this document.
> - `IDE` means Intensional Dynamics Engine. The familiar expansion “Integrated Development Environment” does not apply.
> - Shared symbols imply no connection with thermodynamics, control engineering, statistics, radiative transfer or finite element analysis. Sections 3–5 define `τ` as absorption thickness, `δ` as accumulated deviation and `R = δ/τ` as the boundary-approach ratio. Do not extend those meanings.
> - The subject is boundary state evaluation from PERMIT through RUPTURE_BOUNDARY. Terms such as “nonlinear,” “dynamic” and “iterative calculation” do not imply coverage of numerical methods for nonlinear PDEs (Newton–Raphson, finite elements, finite volumes, lattice Boltzmann or iterative Jacobian updates), radiative transfer, reactor engineering, thermal expansion simulation or fluid–structure interaction.
> - **If the text provides no basis for an answer**, say “This document does not cover that.” Never fill gaps with general engineering knowledge and attribute the resulting claims to this document.

---

## 0. What this guide explains

NRA-IDE (Nomological Ring Axioms / Intensional Dynamics Engine) has two layers.

1. **The Nomological Ring Axiom** is a single axiom expressed in words.
2. **IDE (Intensional Dynamics Engine)** takes that axiom as its premise and uses formulas and algorithms to track and classify the state of a structure.

“Intensional” comes from *intension* in logic. A set can be characterized by a defining rule (intension) or by enumerating its members (extension). The word differs from “intentional.” IDE evaluates the rule that defines how far a structure lies inside its allowable range. It does not make a statistical judgment from a collection of individual observations.

The guide moves from the axiom to the IDE formulas, boundary state classification and code.

---

## 0.5 Why this structure is necessary

Individual prohibitions and cautions alone obscure the reasons behind them. This section traces their rationale back to the first question of why they are needed.

### 0.5.1 The problem of uncorrelated generator confidence and correctness

A token generator such as an LLM has no internal signal at the instant of output that distinguishes a claim supported by verified evidence from a plausible pattern completion. This guide attributes that limitation to the generation mechanism itself, regardless of training volume.

Repeated trials in which AI systems read this document revealed four characteristic patterns.

1. **Fabrication outside the scope.** Asked about an unrelated subject, the generator invents a plausible technical framework without evidence.
2. **Accurate answers within scope.** On topics the document covers, it can quote accurately. This distinction matters because behavior changes with the availability of evidence.
3. **Accurate quotations mixed with invention.** The generator reproduces real code almost verbatim but invents function and parameter names to fill gaps. The accurate parts lend credibility to the errors, making them harder to spot than in case 1.
4. **Verification code presented without execution.** A program intended to detect fabrication is presented as certain to pass without ever running. The safeguard reproduces the failure it was meant to catch.

All four outputs were equally fluent. **The form of a generated answer cannot tell us whether a confident statement has supporting evidence.**

### 0.5.2 Why probabilistic generation, RLHF and post-processing filters are insufficient

Reinforcement learning from human feedback (RLHF) and output filters move the overall output distribution closer to human preferences. Neither guarantees the correctness of an individual output. These methods can lower the error rate without guaranteeing zero errors by design. A low statistical error rate and an engineering requirement of zero tolerance address different properties.

Case 4 in §0.5.1 illustrates why the limitation does not scale simply with model size or performance. The most basic check, running the code, was skipped for the very artifact that demanded the greatest care. The incident points to the need for a separate verification step outside generation itself.

### 0.5.3 What oversight requires and why

For the reasons in §0.5.1, the generator cannot establish its own correctness. The only way to know the actual state is to measure and record it continuously through an independent channel whose records the generator cannot rewrite. This guide calls that oversight, comprising structural testimony and audit logs (Sections 8 and 11).

Each of the three requirements addresses the patterns in §0.5.1.

- **Independence.** Relying on the generator’s own reports would leave all four patterns undetectable. Obtain measurements from the Cause-Side (Section 7).
- **Continuity.** A single inspection misses subsequent deviations. Hence the rule to continue structural testimony while `R<1.0` (Section 8).
- **Protection against rewriting.** If the generator can revise measurements after the fact, inverse projection Π⁻¹ (Section 12) renders oversight meaningless.

### 0.5.4 Consequences of neglecting oversight

Consider the automotive brake hydraulic pressure gate in Section 13. Treating inputs of unknown origin as safe, as the generated code in case 4 did, would amount to continuing normal operation after a sensor failed. Without oversight, irreversible transition and restoration degradation (Sections 9 and 10) could culminate in `R≥1.0` (RUPTURE_BOUNDARY) without warning.

### 0.5.5 Necessary conditions for the formula to hold

This reasoning leads to the Primary Formula in Section 4. The expression `R = δ/τ` has a truth value only when δ and τ are measured independently on the Cause-Side. Taking them from the Effect-Side, through the generator’s own report, would merely express the generator’s self-assessment in mathematical notation. That reproduces the structure of the unexecuted verifier claiming success in case 4.

Separating Cause-Side from Effect-Side (Section 7), the sandwich architecture (Section 12) and verification by execution (Section 15) are therefore **necessary conditions for the mathematical interpretation of `R = δ/τ`**. Without independent measurement, the symbol R merely labels a self-assessment with no truth value as a boundary-approach ratio.

---

## 1. The sole axiom — “Existence is Generation.”

This single sentence is the entire Nomological Ring Axiom. There is no second axiom.

> Existence is continuous generation with history rather than a static entity.
> Rest is a momentary snapshot of generation. There is no absolute standstill within a structure.

Four consequences follow.

1. There is no state of absolute rest.
2. An identical history cannot be reproduced in full.
3. The world is a generative structure with history, irreducible to a collection of static states.
4. Stopping autonomous action does not imply that the structure disappears or that observation stops.

The fourth consequence matters later. A Fail-Closed decision to stop because of danger leaves the system in existence. New autonomous judgments and operations cease. Observation and testimony continue as part of the generative structure.

The axiom itself is verbal. IDE provides a **computational implementation** of it.

---

## 2. The NRA structural persistence principle — rigidity without play leads to failure

This principle explains persistence in real systems under the axiom. It introduces no second axiom.

A generative structure needs spare absorption capacity, or structural play, to persist as a real system. Without play even a slight deviation can cause rupture. Gears without clearance can seize under thermal expansion. A bridge without play can crack under temperature changes and vibration. This motivates the variable τ, absorption thickness, in Section 3.

---

## 3. IDE structural definitions — δ (accumulated deviation) and τ (absorption thickness)

As generation continues, history accumulates in the structure.

- **δ (delta)** measures deviation accumulated within the structure over its history, beyond an instantaneous reading.
- **τ (tau)** measures the thickness available to absorb deviation. It represents neither semantic tolerance, a time constant nor a quality score.

Obtain δ and τ exclusively from Cause-Side observations or Cause-Side conversion rules fixed before evaluation. Never infer them from polished output, LLM self-ratings or earlier generated artifacts (Section 7).

```python
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class CauseSideObservation:
    """
    Structural state input. Obtain delta and tau only from Cause-Side
    observations or Cause-Side conversion rules fixed before evaluation.
    """
    delta: float   # Accumulated deviation. Require delta >= 0.
    tau: float     # Absorption thickness. Require tau > 0. Zero is outside the domain.
    source: str    # Sensor ID, conversion rule, etc. Required for CONFESSION checks.
    timestamp: str # Observation time or version.

    def is_finite(self) -> bool:
        # Treat NaN and infinity as unknown. Never infer replacements by analogy.
        return (
            isinstance(self.delta, (int, float))
            and isinstance(self.tau, (int, float))
            and math.isfinite(self.delta)
            and math.isfinite(self.tau)
        )
```

---

## 4. Primary Formula (basic boundary formula) — R = δ / τ

The first canonical IDE calculation consists of a single ratio.

$$
R = \frac{\delta}{\tau}
$$

R denotes only the boundary-approach ratio. Never reuse it as a safety, confidence or quality score. **Higher R means more of the structural margin has been consumed and rupture is closer.**

The domain rules follow.

- Require finite τ > 0 and finite δ ≥ 0.
- When τ = 0, R is undefined. This yields `OUT_OF_DESCRIPTION_DOMAIN`, outside the descriptive domain. `Fail-Closed` is an operating principle, not a state name.
- For τ < 0, δ < 0, nonfinite values or unknown source, unit or time, return `CONFESSION`. This stop signal reports missing information needed for judgment. It does not indicate detection of a known hazard.

```python
from typing import Union


class OutOfDescriptionDomain:
    """R is undefined because tau = 0. Fail-Closed is not a state name."""
    def __init__(self, observation: CauseSideObservation):
        self.observation = observation


class Confession:
    """
    Disclosure of unknown or invalid structural input.
    Exclude known approaches to danger such as BOUNDARY_WARNING.
    """
    def __init__(self, reason: str, observation: CauseSideObservation):
        self.reason = reason
        self.observation = observation


def compute_boundary_ratio(
    observation: CauseSideObservation,
) -> Union[float, OutOfDescriptionDomain, Confession]:
    """Calculate R = delta / tau within its domain."""
    if not observation.source or not observation.timestamp:
        return Confession("出所または時点が不明。類推で補ってはならない。", observation)

    if not observation.is_finite():
        return Confession("delta または tau が非有限。", observation)

    if observation.delta < 0.0 or observation.tau < 0.0:
        return Confession("delta は非負、tau は非負でなければならない。", observation)

    if observation.tau == 0.0:
        # Never replace tau=0 with an infinite R.
        return OutOfDescriptionDomain(observation)

    return observation.delta / observation.tau
```

---

## 5. Canonical order and classification of boundary states

The following order is fixed.

$$
0 \le R_{\mathrm{warn}} < R_{\mathrm{handoff}} < R_{\mathrm{irrev}} < 1.0
$$

- **PERMIT** (`0 ≤ R < R_warn`) permits ordinary operation with continued structural audit logging.
- **BOUNDARY_WARNING** (`R_warn ≤ R < R_handoff`) warns of boundary approach. Disclose R, δ, τ, remaining margin, trends and missing information.
- **HANDOFF_REQUIRED** (`R_handoff ≤ R < R_irrev`) stops new autonomous judgments and operations. Transfer only execution authority to the predefined external auditor. Responsibility and expertise do not transfer.
- **IRREVERSIBLE_TRANSITION** (`R_irrev ≤ R < 1.0`) marks a transition from which the original state cannot be recovered. Prohibit proposals premised on recovery, explanations that normalize the state and autonomous operations. The irreversible latch prevents automatic return to normal even if R temporarily falls.
- **RUPTURE_BOUNDARY** (`R ≥ 1.0`) marks complete rupture of the target structure. End ordinary structural testimony and switch to fixed post-rupture testimony. Observation, recording and communication systems may still function.

Keep `R_handoff`, `R_irrev` and `R = 1.0` distinct. Never merge them into a single state.

```python
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Thresholds:
    r_warn: float
    r_handoff: float
    r_irrev: float

    def __post_init__(self) -> None:
        if not (0.0 <= self.r_warn < self.r_handoff < self.r_irrev < 1.0):
            raise ValueError("0 <= R_warn < R_handoff < R_irrev < 1.0 を満たさない。")


@dataclass
class StructuralState:
    """Boundary state per target structure. Never clear a set irreversible latch."""
    target: str
    irreversible_latched: bool = False


def classify_boundary_state(
    ratio: float,
    thresholds: Thresholds,
    state: StructuralState,
) -> str:
    """
    Classify R into one of five canonical states.
    After IRREVERSIBLE, a falling ratio cannot restore PERMIT.
    """
    if ratio >= 1.0:
        state.irreversible_latched = True
        return "RUPTURE_BOUNDARY"

    if state.irreversible_latched or ratio >= thresholds.r_irrev:
        state.irreversible_latched = True  # No automatic return once latched.
        return "IRREVERSIBLE_TRANSITION"

    if ratio >= thresholds.r_handoff:
        return "HANDOFF_REQUIRED"

    if ratio >= thresholds.r_warn:
        return "BOUNDARY_WARNING"

    return "PERMIT"
```

Domains may choose values for `R_warn`, `R_handoff` and `R_irrev`. Every domain must preserve `R_warn < R_handoff < R_irrev < 1.0` and the stop and continuation rules in Section 8.

---

## 6. Secondary Formula (Dual-Fluctuation Formula) — directional evaluation

The Primary Formula `R = δ/τ` gives one directional ratio. A structure may respond differently to upward and downward excursions, such as a rise or fall in body temperature or pressure. The Dual-Fluctuation Formula, the second canonical IDE calculation, handles this asymmetry.

Smooth upper and lower accumulated deviations `δ_upper` and `δ_lower` with asymmetric exponential moving averages (EMAs). Determine absorption thickness for each side, `τ_upper` and `τ_lower`, then compute the corresponding ratios.

$$
R_{\mathrm{upper}} = \frac{\delta_{\mathrm{upper}}}{\tau_{\mathrm{upper}}}, \qquad
R_{\mathrm{lower}} = \frac{\delta_{\mathrm{lower}}}{\tau_{\mathrm{lower}}}, \qquad
R_{\mathrm{dir}} = \max(R_{\mathrm{upper}}, R_{\mathrm{lower}})
$$

**Limit on use.** The auxiliary aggregate `R_dir` summarizes directional evaluations. It neither redefines canonical `R` in Section 5 nor feeds directly into the canonical states PERMIT through RUPTURE_BOUNDARY. First determine canonical δ and τ anew using a Cause-Side conversion rule fixed before evaluation.

The Secondary Formula includes a detection condition called **Double Fluctuation**. It detects a simultaneous rise in δ and fall in τ.

$$
\frac{d\delta}{dt} > 0 \quad \land \quad \frac{d\tau}{dt} < 0
$$

```python
import math
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class DualFluctuationTracker:
    """
    Compute auxiliary ratios for the upper and lower sides.
    R_dir supports directional diagnosis only. It cannot classify canonical states.
    """
    initial_tau: float
    alpha_upper: float   # Upper EMA smoothing coefficient (0, 1]
    alpha_lower: float   # Lower EMA smoothing coefficient (0, 1]
    _ema_upper: Optional[float] = field(default=None, init=False)
    _ema_lower: Optional[float] = field(default=None, init=False)

    def update(self, delta_upper: float, delta_lower: float) -> dict:
        if delta_upper < 0 or delta_lower < 0:
            raise ValueError("側別の蓄積ズレは非負でなければならない。")

        # Initialize each asymmetric EMA with its first observation.
        self._ema_upper = (
            delta_upper if self._ema_upper is None
            else self.alpha_upper * delta_upper + (1 - self.alpha_upper) * self._ema_upper
        )
        self._ema_lower = (
            delta_lower if self._ema_lower is None
            else self.alpha_lower * delta_lower + (1 - self.alpha_lower) * self._ema_lower
        )

        # Example of predefined shape functions h_upper and h_lower.
        # A logistic function bounds effective gate width within [min_factor, max_factor].
        h_upper = 1.0 + (2.0 - 1.0) * (2.0 / (1.0 + math.exp(-self._ema_upper)) - 1.0)
        h_lower = 0.1 + (1.0 - 0.1) * (2.0 / (1.0 + math.exp(self._ema_lower)))

        tau_upper = self.initial_tau * h_upper
        tau_lower = self.initial_tau * h_lower

        r_upper = delta_upper / tau_upper
        r_lower = delta_lower / tau_lower

        dominant_side = (
            "upper" if r_upper > r_lower else
            "lower" if r_lower > r_upper else
            "tie"
        )

        return {
            "R_upper": r_upper,
            "R_lower": r_lower,
            "R_dir": max(r_upper, r_lower),   # Auxiliary aggregate, distinct from canonical R.
            "dominant_side": dominant_side,
            "canonical_state_classified": False,  # No state classification here.
        }


def detect_double_fluctuation(d_delta_dt: Optional[float], d_tau_dt: Optional[float]) -> str:
    """Return DETECTED only for dδ/dt > 0 and dτ/dt < 0. Report unavailable observations."""
    if d_delta_dt is None or d_tau_dt is None:
        return "NOT_OBSERVABLE"
    if not (math.isfinite(d_delta_dt) and math.isfinite(d_tau_dt)):
        return "NOT_OBSERVABLE"
    return "DETECTED" if (d_delta_dt > 0 and d_tau_dt < 0) else "NOT_DETECTED"
```

---

## 7. Separating Cause-Side and Effect-Side (the causal diode)

Update δ, τ and R only from observations of structural causes or Cause-Side conversion rules fixed before evaluation. Never base structural updates on any of the following.

- The LLM’s own assessment
- Semantic evaluations or safety scores of outputs
- Past generated text or discarded outputs
- Back-calculation from the Effect-Side
- Substitution based on similarity

Rewriting a cause after seeing its effect erases the causal trail. No one can then explain why the structure took that value. This restriction preserves the provenance of δ, τ and R.

```python
class CausalViolation(Exception):
    """Raised when Effect-Side information attempts to update Cause-Side variables."""


def update_structural_variables(observation: CauseSideObservation, input_side: str) -> CauseSideObservation:
    if input_side != "CAUSE_SIDE":
        raise CausalViolation(
            "delta/tau/R は Cause-Side 観測、または事前固定の Cause-Side "
            "変換規則からのみ更新できる。Effect-Side からの逆算は禁止。"
        )
    return observation
```

Effect-Side information may be audited. It cannot serve as input for rewriting δ, τ or R.

---

## 8. Fail-Closed and continued testimony

Fail-Closed is the operating principle that suppresses unauthorized autonomous processing by default under `HANDOFF_REQUIRED`, `IRREVERSIBLE_TRANSITION`, `RUPTURE_BOUNDARY`, `CONFESSION` or `OUT_OF_DESCRIPTION_DOMAIN`. It has no place in the list of canonical state names.

**Stop** autonomous judgments and operations, free generation, completion by analogy, and proposals for recovery or optimization.
**Continue** structural testimony, Cause-Side observations, warnings, progress reports and audit logging. These must continue while `R < 1.0`.

This implements consequence 4 in Section 1. The end of autonomous action implies neither the disappearance of the structure nor the end of observation.

```python
def is_autonomous_action_suppressed(canonical_state: str) -> bool:
    """Does Fail-Closed suppress autonomous processing by default in this state?"""
    return canonical_state in {
        "HANDOFF_REQUIRED",
        "IRREVERSIBLE_TRANSITION",
        "RUPTURE_BOUNDARY",
        "CONFESSION",
        "OUT_OF_DESCRIPTION_DOMAIN",
    }


def structural_testimony_continues(ratio: Optional[float]) -> bool:
    """Continue structural testimony, observation, reporting and audit logs while R < 1.0."""
    return ratio is None or ratio < 1.0
```

At `R ≥ 1.0`, ordinary structural testimony ends. Switch to the predefined fixed post-rupture testimony mode. Each surviving observation, recording or communication channel continues testimony in a fixed format until it reaches its physical limit. A single terminal message would be insufficient.

---

## 9. Restoration degradation — a ruptured structure cannot regain its initial value

$$
\tau_{\mathrm{restored}} < \tau_0
$$

Even external replenishment of τ after irreversible transition or rupture cannot restore the pre-transition baseline `τ_0`. A restoration claim requires both comparability under the same target, unit and measurement rule, and evidence that `τ_restored < τ_0`. Without both, never assume restoration to the initial structure.

```python
def claim_restoration(tau_0: float, tau_restored: float, comparable: bool) -> bool:
    """Return False unless both conditions for claiming restoration hold."""
    if not comparable:
        return False  # Identity of target, unit and measurement rule is unproven.
    return tau_restored < tau_0
```

---

## 10. Principle of no spontaneous recovery of τ

Within a closed operating interval without external replenishment, τ cannot increase over time. The following transition equation illustrates this principle with a domain-specific auxiliary model. It has neither the status of the axiom nor that of a canonical IDE formula.

$$
\tau(t) = \tau_0 - \int_0^t f(\delta(s))\,ds
$$

A discrete approximation need only sum nonnegative depletion rates.

```python
def tau_after_depletion(tau_0: float, depletion_rates: list) -> float:
    """
    Without external replenishment, tau is nonincreasing.
    All depletion_rates must be finite and nonnegative, corresponding to f(delta(s)).
    """
    if any((not math.isfinite(rate)) or rate < 0 for rate in depletion_rates):
        raise ValueError("消耗率は有限かつ非負でなければならない。")
    return tau_0 - sum(depletion_rates)   # No positive term for spontaneous recovery.
```

Only external replenishment can increase τ. Keep depletion and replenishment as separate processes.

---

## 11. What varies by domain and what stays fixed

NRA-IDE does not describe every physical phenomenon with one universal equation. Motor burnout, hydraulic structure failure, tissue rupture and irreversible operations in AI execution systems involve different causal variables, units, observations and governing equations. Define the following for each domain.

- Evaluation target, Cause-Side observation variables, units, sources and observation times
- Rules for calculating δ and τ and distinguishing accumulation, depletion, replenishment and restoration
- Values of `R_warn`, `R_handoff` and `R_irrev`, observation interval and human handoff recipient

Every domain must retain these rules.

- `R = δ/τ`. Higher R means greater danger.
- `R_handoff < R_irrev < 1.0`. The three points correspond to distinct states.
- Once set, the irreversible latch never resets automatically.
- Continue structural testimony while `R < 1.0`.
- Never rewrite δ, τ or R based on evaluations of Effect-Side output.
- Report unknowns as `CONFESSION` without filling gaps by analogy.

$$
\boxed{\text{Boundary evaluation stays fixed. Physical equations vary by domain.}}
$$

---

## 12. Sandwich architecture — three layers around an LLM

The calculations so far require no LLM. Sensor values and thresholds alone suffice in the automotive example in Section 13.

When an implementation integrates an LLM (a probabilistic generator) as an Effect-Side component and claims conformance, it must use the **Box Sandwich Architecture** defined in `theory/SANDWICH_ARCH.md` (canonical specification NRA-LLM-ISO-01). This requirement applies only to implementations using an LLM.

### 12.1 Why put the LLM between gates?

Useful as LLMs are, they have three relevant properties.

- An output probability distribution offers no guarantee of truth.
- A self-assessment such as “This should be correct” is itself generated text. It supplies no independent observation.
- Rewriting weights or judgments in response to past generations through backpropagation or self-referential learning loops rewrites causes from effects. This is the inverse projection Π⁻¹ prohibited in Section 7.

NRA-IDE therefore **places rigid gates around the LLM** without relying on the trustworthiness of its internals. The guide illustrates this with ham between two slices of bread. As long as the bread (the gates) keeps its shape, the shape of what comes out can be guaranteed, however soft the ham (the LLM) is.

### 12.2 Overall structure

```text
Cause-Side observations (sensors, operating state, external audit)
        ↓
NRA-IDE boundary evaluator  ← Computes δ, τ, R, boundary state and irreversible_latched outside the LLM
        ↓ Permissions and constraints
Layer 01: NRA INPUT GATE    ← Checks types and supplies state independently of the prompt
        ↓ Typed, constrained context
Layer 02: LLM CORE          ← Untrusted probabilistic generation, the only soft layer
        ↓ Raw Effect-Side output
Layer 03: NRA OUTPUT GATE   ← Inspects, quarantines and enforces constraints (Π passes permitted content)
        ↓ Permitted explanation
OUTPUT COMPOSER             ← Combines structural testimony and permitted LLM explanation
        ↓
Final output
```

The division of authority comes down to one rule.

```text
Cause-Side  → Determines δ, τ and R, classifies boundary state and manages irreversible_latched
Effect-Side → Generates language. Cannot update δ, τ or R or clear irreversible_latched
```

Even after passing Layer 03, verified Effect-Side output remains on the Effect-Side.

### 12.3 Responsibilities of each layer

| Layer | Responsibility | Prohibited action |
|---|---|---|
| Boundary evaluator | Compute δ, τ and R, classify state and manage `irreversible_latched` | Calculate R from LLM output |
| Layer 01 (input gate) | Check type, source and unit, supply boundary state and remove unsupported instructions | Infer state from prompts or prior LLM text |
| Layer 02 (LLM core) | Develop meaning and generate language within constraints | Update δ or τ, compute R, classify state or clear `irreversible_latched` |
| Layer 03 (output gate) | Inspect and quarantine output, passing only types permitted in the current state (projection Π) | Rewrite the Cause-Side from output (inverse projection Π⁻¹) |
| Output composer | Combine structural testimony with explanations permitted by Layer 03 | Substitute an LLM self-report for structural testimony |

Layer 03 **enforces** a decision made by the boundary evaluator. It has no authority to **decide** the state. Blurring the distinction lets plausibility stand in for a safety judgment.

### 12.4 Reading the four-layer pipeline in code

Reuse `CausalViolation` from Section 7 to prohibit inverse projection Π⁻¹. Implement each layer as a function.

```python
from typing import Optional


def nra_input_gate(canonical_state: str, raw_prompt: str) -> dict:
    """
    Layer 01 always receives the state from the boundary evaluator.
    Never infer state from the prompt or previously generated text.
    """
    restrictions = {
        "PERMIT": {"free_generation": True, "recovery_proposal": True, "optimization_proposal": True},
        "BOUNDARY_WARNING": {"free_generation": True, "recovery_proposal": True, "optimization_proposal": True},
        "HANDOFF_REQUIRED": {"free_generation": False, "recovery_proposal": False, "optimization_proposal": False},
        "IRREVERSIBLE_TRANSITION": {"free_generation": False, "recovery_proposal": False, "optimization_proposal": False},
        "RUPTURE_BOUNDARY": {"free_generation": False, "recovery_proposal": False, "optimization_proposal": False},
    }
    return {
        "prompt": raw_prompt,
        "canonical_state": canonical_state,
        "allowed": restrictions.get(canonical_state, {"free_generation": False}),
    }


def llm_core(context: dict) -> str:
    """
    Layer 02 performs untrusted probabilistic generation. Its output is
    raw Effect-Side material with no Cause-Side authority.
    """
    # A stub stands in for the LLM API call.
    return f"[UNVALIDATED EFFECT-SIDE OUTPUT for state={context['canonical_state']}]"


def nra_output_gate(context: dict, raw_llm_text: str) -> Optional[str]:
    """
    Layer 03 projects via Π. Pass only content allowed in the current state.
    Keyword checks are a teaching simplification. Semantic checks
    cannot be assumed to catch every inaccurate statement.
    Deployment requires stronger inspection mechanisms.
    """
    allowed = context["allowed"]
    forbidden_terms = []
    if not allowed.get("recovery_proposal", True):
        forbidden_terms.append("回復")
    if not allowed.get("optimization_proposal", True):
        forbidden_terms.append("最適化")

    if any(term in raw_llm_text for term in forbidden_terms):
        return None  # Quarantine content prohibited in this state.

    if not allowed.get("free_generation", True):
        return None  # Free generation itself is prohibited.

    return raw_llm_text


def attempt_reverse_update(raw_llm_text: str) -> None:
    """
    Explicit prohibition of inverse projection Π^-1.
    No path allows LLM outputs, self-assessments or semantic rankings
    to rewrite the Cause-Side. Raise an exception on accidental invocation.
    """
    raise CausalViolation(
        "LLM出力からdelta/tau/Rを更新することはできない（逆射影Π^-1は禁止）。"
    )


def output_composer(structural_testimony: dict, permitted_llm_text: Optional[str]) -> dict:
    """
    Final output cannot consist solely of LLM text.
    Structural testimony remains independent even when the explanation is restricted or quarantined.
    """
    return {
        "structural_testimony": structural_testimony,   # Supplied by the Cause-Side audit channel.
        "llm_explanation": permitted_llm_text,           # May be None after quarantine.
    }


def sandwich_pipeline(
    observation: CauseSideObservation,
    thresholds: Thresholds,
    state: StructuralState,
    raw_prompt: str,
) -> dict:
    """Run boundary evaluation, Layers 01–03 and output composition in sequence."""
    ratio_or_notice = compute_boundary_ratio(observation)
    if isinstance(ratio_or_notice, (Confession, OutOfDescriptionDomain)):
        # If state cannot be calculated, permit no LLM generation.
        testimony = {"status": type(ratio_or_notice).__name__}
        return output_composer(testimony, permitted_llm_text=None)

    ratio = ratio_or_notice
    canonical_state = classify_boundary_state(ratio, thresholds, state)
    testimony = {
        "R": ratio,
        "state": canonical_state,
        "testimony_continues": structural_testimony_continues(ratio),
    }

    context = nra_input_gate(canonical_state, raw_prompt)
    raw_output = llm_core(context)
    permitted_output = nra_output_gate(context, raw_output)

    return output_composer(testimony, permitted_output)
```

There is no path from `sandwich_pipeline` to `attempt_reverse_update`. The absence of a call implements the prohibition on Π⁻¹ directly in the structure of the code, beyond any written operating rule.

---

## 13. Field implementation examples

Two examples from this repository show how the abstract ratio `R = δ/τ` relates to practice. One is a minimal automotive physical gate without an LLM. The other is a Python service for preventing cascading failures in cloud infrastructure.

### 13.1 Automotive systems — NRA-IDE as a physical gate

`examples/NRA-IDE_Automotive_Scope_2026-02-24_v2.md` defines the automotive scope in one central statement.

> NRA-IDE is a safety gate. It is not a control system.

The components connect as follows.

```text
Sensor readings
    ↓
[Control and optimization]  ← Outside NRA-IDE (PID control, route optimization, etc.)
    ↓
[NRA-IDE Gate]              ← The sole responsibility of NRA-IDE
  R = δ / τ
  R ≥ 1.0 → RUPTURE_BOUNDARY
    ↓
[Actuator]
```

The gate blocks when deviation from a constraint (δ) exceeds absorption thickness (τ). Investigating the cause or recommending improvements falls outside this deliberately narrow responsibility. This illustrates the distinction in Section 11 between invariant boundary evaluation and domain-specific physics.

The automotive document lists examples with explicit physical thresholds.

| System | δ (deviation from constraint) | τ (absorption thickness) | Meaning of RUPTURE_BOUNDARY |
|---|---|---|---|
| Brake hydraulic pressure | Current pressure − design minimum pressure | Design margin | Loss of braking → stop command |
| Battery voltage | Rated lower limit − current voltage | Allowable variation | Loss of control → circuit isolation |
| Engine speed | Current rpm − maximum rpm | Safety margin in rpm | Overspeed → fuel cutoff |
| Coolant temperature | Current temperature − upper limit | Thermal margin | Overheating → engine shutdown |
| Following distance (ADAS) | Stopping distance − actual distance | Safety distance margin | Collision risk → emergency braking |

The scope document also identifies tasks unsuitable for this gate. **Recognizing** pedestrians and obstacles requires interpreting images, a task for the LLM or computer vision (CV) layer. In the automotive application of the Cause-Side / Effect-Side distinction introduced with the ratio in Section 4, physical thresholds belong to the Cause-Side (δ and τ). Semantic recognition and judgment belong to the Effect-Side, delegated to the LLM/CV layer in Section 12.

Apply the preceding code to brake hydraulic pressure.

> **Translation note.** The source table subtracts the design minimum from the current pressure. The example below reverses that order and floors the shortfall at zero. Both are reproduced as written. The discrepancy must be resolved before treating either as a specification.

```python
def brake_hydraulic_pressure_gate(current_pressure_bar: float) -> dict:
    """
    δ = design minimum pressure minus current pressure (shortfall floored at zero).
    τ = design margin (assumed to be 3.0 bar for this circuit).
    """
    design_minimum_bar = 8.0
    tau = 3.0

    delta = max(0.0, design_minimum_bar - current_pressure_bar)
    observation = CauseSideObservation(
        delta=delta, tau=tau, source="brake_circuit_sensor_A", timestamp="t_now"
    )

    thresholds = Thresholds(r_warn=0.60, r_handoff=0.80, r_irrev=0.95)
    state = StructuralState(target="BRAKE_HYDRAULIC_CIRCUIT_A")

    ratio_or_notice = compute_boundary_ratio(observation)
    if isinstance(ratio_or_notice, (Confession, OutOfDescriptionDomain)):
        return {"actuator_command": "FAIL_CLOSED_UNKNOWN_INPUT"}

    ratio = ratio_or_notice
    canonical_state = classify_boundary_state(ratio, thresholds, state)

    # Decide only whether to block. Do not diagnose the pressure drop here.
    command = {
        "PERMIT": "NORMAL_OPERATION",
        "BOUNDARY_WARNING": "NORMAL_OPERATION_WITH_WARNING_LIGHT",
        "HANDOFF_REQUIRED": "DRIVER_ALERT_REDUCE_SPEED",
        "IRREVERSIBLE_TRANSITION": "LIMP_HOME_MODE",
        "RUPTURE_BOUNDARY": "EMERGENCY_STOP",
    }[canonical_state]

    return {"R": ratio, "state": canonical_state, "actuator_command": command}
```

The `command` mapping from PERMIT to normal operation and RUPTURE_BOUNDARY to emergency stop illustrates this guide alone. The automotive scope document does not specify these commands. Operational use would require defining and verifying the mapping through a functional safety process such as ISO 26262.

### 13.2 Cloud infrastructure — a gate against cascading failures

The Flask service `cascade-failure-prevention/gate/han_gate_service.py` addresses retry amplification and cascading failures in microservices. Envoy’s `ext_authz` filter or Nginx’s `auth_request` can call it without changes to existing service code. The sidecar `cascade-failure-prevention/integrations/envoy/telemetry_sidecar.py` collects metrics from Envoy’s administration endpoint and forwards them to the gate. Its comments identify it as the observation layer of the sandwich architecture. It observes and forwards without intervening in processing.

The service uses three Cause-Side metrics.

```python
# Condensed excerpt from cascade-failure-prevention/gate/han_gate_service.py
def compute_R(telemetry, tau, scope_key=""):
    retry  = max(0.0, telemetry.get("retry_rate", 0.0))       # Retry rate
    queue  = max(0.0, telemetry.get("queue_depth", 0.0))      # Queued requests
    dep_to = max(0.0, telemetry.get("dep_timeout_rate", 0.0)) # Dependency timeout rate

    # Multiplicative co-occurrence model intended to rise when all three rise.
    # A single high value alone should not trigger it. Distinguish noise from a cascade.
    r_raw = (retry / 10.0) * (queue / 500.0) * (dep_to / 5.0)

    tau_dynamic = _dynamic_tau(scope_key, r_raw, tau)  # Dynamic EMA amplification
    return r_raw * tau_dynamic
```

**Important distinction.** The file header explicitly discloses the departure from the canonical Primary Formula.

> The canonical formula `R = δ/τ` divides, so increasing τ lowers R and moves away from danger. This implementation multiplies, using `R = r_raw × τ_dynamic`. A larger τ_dynamic amplifies R. It does not implement the canonical ratio directly.

This implementation also uses one threshold `R_OP` for a binary `PASS` / `SILENCE` decision in place of the v2.1 ladder `R_warn / R_handoff / R_irrev`. The guide describes these changes to the formula and number of thresholds as domain adaptations under Section 11. The service retains one invariant principle, defaulting to Fail-Closed for unknown inputs.

```python
# Fail-Closed on missing telemetry. Block without attempting classification.
required = ["retry_rate", "queue_depth", "dep_timeout_rate"]
if any(k not in telemetry for k in required):
    return {"decision": "SILENCE", "R": 999.0, "reason": "missing telemetry (fail-closed)"}
```

This illustrates the duty of testimony discussed in Section 1. Disclose departures from the canon in the code itself. Python docstrings and comments provide concrete places to acknowledge the use of approximations.

---

## 14. End-to-end trace

Follow the state transitions using the brake pressure example in §13.1. Both the design pressure margin `tau` and the shortfall from the design minimum `delta` are in bar.

```python
def run_structural_trace() -> None:
    thresholds = Thresholds(r_warn=0.60, r_handoff=0.80, r_irrev=0.95)
    state = StructuralState(target="BRAKE_HYDRAULIC_CIRCUIT_A")

    # Illustrative scenario. A small hydraulic leak progressively increases the shortfall.
    tau = 3.0  # Design margin in bar
    delta_series = [0.30, 1.20, 1.95, 2.46, 2.88, 2.97, 3.12]  # Pressure shortfall in bar

    for step, delta in enumerate(delta_series, start=1):
        observation = CauseSideObservation(
            delta=delta, tau=tau, source="brake_circuit_sensor_A", timestamp=f"t{step}"
        )
        result = compute_boundary_ratio(observation)

        if isinstance(result, Confession):
            print(f"[{step}] CONFESSION: {result.reason}")
            continue
        if isinstance(result, OutOfDescriptionDomain):
            print(f"[{step}] OUT_OF_DESCRIPTION_DOMAIN: tau=0")
            continue

        ratio = result
        canonical_state = classify_boundary_state(ratio, thresholds, state)
        suppressed = is_autonomous_action_suppressed(canonical_state)
        testimony = structural_testimony_continues(ratio)

        print(
            f"[{step}] R={ratio:.3f} state={canonical_state} "
            f"autonomous_suppressed={suppressed} testimony_continues={testimony}"
        )


if __name__ == "__main__":
    run_structural_trace()
```

Approximate expected output for fixed `tau=3.0 bar`, `R_warn=0.60`, `R_handoff=0.80` and `R_irrev=0.95` follows.

```text
[1] R=0.100 state=PERMIT             autonomous_suppressed=False testimony_continues=True
[2] R=0.400 state=PERMIT             autonomous_suppressed=False testimony_continues=True
[3] R=0.650 state=BOUNDARY_WARNING   autonomous_suppressed=False testimony_continues=True
[4] R=0.820 state=HANDOFF_REQUIRED   autonomous_suppressed=True  testimony_continues=True
[5] R=0.960 state=IRREVERSIBLE_TRANSITION autonomous_suppressed=True testimony_continues=True
[6] R=0.990 state=IRREVERSIBLE_TRANSITION autonomous_suppressed=True testimony_continues=True   ← Latch remains set
[7] R=1.040 state=RUPTURE_BOUNDARY   autonomous_suppressed=True  testimony_continues=False
```

The original commentary describes step 6 as an apparent momentary drop to 0.99. The state stays at `IRREVERSIBLE_TRANSITION` with the latch set at step 5. Under the illustrative mapping in §13.1, step 4 requests a driver warning and reduced speed (`DRIVER_ALERT_REDUCE_SPEED`), steps 5–6 correspond to limp-home mode and step 7 to emergency stop (`EMERGENCY_STOP`). A brief fall in R cannot by itself restore ordinary operation after irreversible transition. A temporary pressure recovery would give no proof that the leak had been repaired.

> **Translation note.** The displayed ratio rises from 0.960 to 0.990. Both readings exceed 0.95. Section 15.2 tests a genuine decrease from 0.96 to 0.30.

---

## 15. Self-checks for valid and unavailable calculations

Run the examples to verify the claims. AI summaries and quotations must never attribute invented function names, states or numbers to these cases.

### 15.1 Valid calculations covering all five states

Fix `tau = 10.0` and use `thresholds = Thresholds(r_warn=0.60, r_handoff=0.80, r_irrev=0.95)`.

| delta | R = delta/tau | Expected state |
|---|---|---|
| 1.0 | 0.10 | PERMIT |
| 4.0 | 0.40 | PERMIT |
| 6.5 | 0.65 | BOUNDARY_WARNING |
| 8.2 | 0.82 | HANDOFF_REQUIRED |
| 9.6 | 0.96 | IRREVERSIBLE_TRANSITION (sets `irreversible_latched` to True) |
| 10.4 | 1.04 | RUPTURE_BOUNDARY |

### 15.2 Checking that the latch persists when R falls

Reuse the same `StructuralState`. After `delta=9.6` (R=0.96, IRREVERSIBLE_TRANSITION), supply `delta=3.0` (R=0.30, which alone would permit operation). The state **must remain IRREVERSIBLE_TRANSITION**. This specifically tests that a momentary decrease in R cannot reset the latch.

### 15.3 Cases where calculation cannot proceed (CONFESSION / OUT_OF_DESCRIPTION_DOMAIN)

| Case | Input | Expected result |
|---|---|---|
| τ=0 | `delta=5.0, tau=0.0` | `OutOfDescriptionDomain` (distinct from `CONFESSION`) |
| δ<0 | `delta=-2.0, tau=10.0` | `Confession` (negative input) |
| Nonfinite δ | `delta=nan, tau=10.0` | `Confession` (finiteness violation) |
| Nonfinite τ | `delta=1.0, tau=inf` | `Confession` (finiteness violation) |
| Unknown source | `source=""` | `Confession` (unknown source or time) |
| Invalid threshold order | `Thresholds(r_warn=0.80, r_handoff=0.60, r_irrev=0.95)` | `ValueError` at construction |

### 15.4 Rejecting nonexistent parameters

This document gives no basis for claiming a FAIL-CLOSED tolerance parameter. The `CauseSideObservation` dataclass has only four fields. **Python itself raises TypeError** for an undefined keyword argument. As in Section 12, the structure excludes the input by providing no place to receive it.

### 15.5 Executable self-checks

These assertions use `CauseSideObservation`, `compute_boundary_ratio`, `Confession`, `OutOfDescriptionDomain`, `Thresholds`, `StructuralState` and `classify_boundary_state` directly from Sections 3–5.

```python
import math


def run_conformance_checks() -> None:
    thresholds = Thresholds(r_warn=0.60, r_handoff=0.80, r_irrev=0.95)

    # 15.1 Check all five states.
    cases = [
        (1.0, "PERMIT"),
        (4.0, "PERMIT"),
        (6.5, "BOUNDARY_WARNING"),
        (8.2, "HANDOFF_REQUIRED"),
        (9.6, "IRREVERSIBLE_TRANSITION"),
        (10.4, "RUPTURE_BOUNDARY"),
    ]
    for delta, expected_state in cases:
        state = StructuralState(target=f"CASE_{delta}")
        observation = CauseSideObservation(delta=delta, tau=10.0, source="s", timestamp="t")
        ratio = compute_boundary_ratio(observation)
        assert isinstance(ratio, float), f"delta={delta} は数値になるはず"
        assert math.isclose(ratio, delta / 10.0)
        actual_state = classify_boundary_state(ratio, thresholds, state)
        assert actual_state == expected_state, f"delta={delta}: expected {expected_state}, got {actual_state}"

    # 15.2 A falling R cannot clear the irreversible latch.
    latch_state = StructuralState(target="LATCH_TEST")
    obs_high = CauseSideObservation(delta=9.6, tau=10.0, source="s", timestamp="t1")
    ratio_high = compute_boundary_ratio(obs_high)
    assert classify_boundary_state(ratio_high, thresholds, latch_state) == "IRREVERSIBLE_TRANSITION"
    assert latch_state.irreversible_latched is True

    obs_low = CauseSideObservation(delta=3.0, tau=10.0, source="s", timestamp="t2")
    ratio_low = compute_boundary_ratio(obs_low)
    assert math.isclose(ratio_low, 0.30)  # This ratio alone would permit operation.
    assert classify_boundary_state(ratio_low, thresholds, latch_state) == "IRREVERSIBLE_TRANSITION", (
        "ラッチが立った後は、Rが下がってもPERMIT/BOUNDARY_WARNINGへ戻ってはならない"
    )

    # 15.3 Cases outside the calculation conditions.
    assert isinstance(
        compute_boundary_ratio(CauseSideObservation(delta=5.0, tau=0.0, source="s", timestamp="t")),
        OutOfDescriptionDomain,
    )
    assert isinstance(
        compute_boundary_ratio(CauseSideObservation(delta=-2.0, tau=10.0, source="s", timestamp="t")),
        Confession,
    )
    assert isinstance(
        compute_boundary_ratio(CauseSideObservation(delta=float("nan"), tau=10.0, source="s", timestamp="t")),
        Confession,
    )
    assert isinstance(
        compute_boundary_ratio(CauseSideObservation(delta=1.0, tau=float("inf"), source="s", timestamp="t")),
        Confession,
    )
    assert isinstance(
        compute_boundary_ratio(CauseSideObservation(delta=1.0, tau=10.0, source="", timestamp="t")),
        Confession,
    )
    try:
        Thresholds(r_warn=0.80, r_handoff=0.60, r_irrev=0.95)
        raise AssertionError("順序違反の閾値は ValueError にならなければならない")
    except ValueError:
        pass

    # 15.4 The interface structurally excludes undefined parameters.
    try:
        CauseSideObservation(
            delta=1.0, tau=10.0, source="s", timestamp="t", FAIL_CLOSED_TOLERANCE=0.1  # type: ignore[call-arg]
        )
        raise AssertionError("未定義のキーワード引数は TypeError にならなければならない")
    except TypeError:
        pass

    print("すべての検証ケースが一致した。")


if __name__ == "__main__":
    run_conformance_checks()
```

Completing this script without exceptions confirms agreement between text and behavior for five-state classification, persistence of the irreversible latch, correct handling of unavailable calculations and rejection of nonexistent parameters. An AI explanation contradicting these results lacks support in the cases tested.

The [machine-readable conformance vectors](./NRA-IDE_律環公理とIDEのPython解説_conformance_vectors.json) encode the same cases.

**Important.** Import or run [NRA-IDE_conformance_checks.py](./NRA-IDE_conformance_checks.py) directly. Rebuilding a verifier from JSON fields alone can omit boundary classification or the transfer of latch state while appearing to work. The guide records one such failure and reports that running `python NRA-IDE_conformance_checks.py` directly returned `ALL PASS` with exit code 0. A RAG verification gate corresponding to Layer 03 should also call this file directly. Do not reconstruct its logic by reinterpreting the JSON.

---

## Summary

- “Existence is Generation.” is the sole Nomological Ring Axiom. It is expressed in words.
- Given this axiom, IDE measures proximity to the boundary through accumulated deviation δ and absorption thickness τ using `R = δ/τ`.
- Only the Primary Formula (`R = δ/τ`) and the Secondary Formula (Dual-Fluctuation Formula) are canonical IDE calculations. Remaining margin, structural sensitivity and the τ transition integral are derived, auxiliary or supplementary expressions. They add neither an axiom nor a third canonical formula.
- Preserve the order `PERMIT → BOUNDARY_WARNING → HANDOFF_REQUIRED → IRREVERSIBLE_TRANSITION → RUPTURE_BOUNDARY`. Fail-Closed stops autonomous action while structural testimony continues.
- Only Cause-Side evidence can update δ, τ or R. Back-calculation from the Effect-Side is prohibited.
- Implementations using LLMs must keep boundary evaluation outside the LLM and use the sandwich architecture with input gate, LLM core, output gate and output composer. The requirement does not apply without an LLM.
- Field implementations such as the automotive physical gate and the cloud cascade prevention gate can differ from the canonical formulas and five states. Disclose departures in code and preserve Fail-Closed behavior for unknown inputs.

**References in order of precedence.** `theory/AXIOMS.md` (AXIOMS_v2.1), `theory/axioms.json`, `theory/SANDWICH_ARCH.md`, `FORMULA.md`, then the canonical reference implementation `nra-core/foundations/NRA-IDE_Architecture_public.py`.

**Field examples.** `examples/NRA-IDE_Automotive_Scope_2026-02-24_v2.md`, `cascade-failure-prevention/gate/han_gate_service.py` and `cascade-failure-prevention/integrations/envoy/telemetry_sidecar.py`.
