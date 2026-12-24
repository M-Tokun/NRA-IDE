# NRA-IDE Universal Structural Definition

> [!CAUTION]
> **Historical, non-canonical.** The body of each document preserves the thinking as of 2026-01-27. Do not use it as a basis for current specifications, implementation requirements, conformance decisions, or medical judgment. Current definitions are in [AXIOMS.md](../../theory/AXIOMS.md).
>
> **Main differences from the current canon**
>
> - There is exactly one Nomological Ring Axiom: "Existence is Generation." (AXIOMS §2). The "Zeroth Law", the "axiom" about causality, closed systems, or resignation, and the name "Ritsukan Circular Axiom (RCA)" in the body are explanations of that time, not current axioms or names.
> - What stops is autonomous judgment, autonomous operation, and proposals; structural testimony continues (AXIOMS §12). Do not read "silence" in the body as no output.
> - Handoff to a human changes execution authority only; it does not transfer responsibility (AXIOMS §10.3). "Responsibility is always human" in the body is not a current rule.
> - Threshold rules are fixed during an evaluation (AXIOMS §14). Do not use the examples that relax the threshold in an emergency.

**Version**: 1.0
**Last Updated**: 2026-01-27
**Repository**: https://github.com/M-Tokun/NRA-IDE

---

## Overview

This directory contains the English edition of the Universal Structural Definition for NRA-IDE (Nomological Ring Axioms / Intensional Dynamics Engine).

---

## Document Structure

| File Name | Description | Reading Time | Target Audience |
|-----------|-------------|--------------|-----------------|
| [NRA-IDE_Universal_Definition_v1_0_full_EN.md](./NRA-IDE_Universal_Definition_v1_0_full_EN.md) | **Full Version** — Complete 8-chapter definition | 30–40 min | Everyone (Required) |
| [NRA-IDE_Quick_Reference_EN.md](./NRA-IDE_Quick_Reference_EN.md) | **Quick Reference** — Core principles only | 5 min | Decision makers, First-time readers |
| [NRA-IDE_Implementation_Guide_EN.md](./NRA-IDE_Implementation_Guide_EN.md) | **Implementation Guide** — Code examples and patterns | 20–30 min | Engineers, Implementers |
| [NRA-IDE_Checklist_EN.md](./NRA-IDE_Checklist_EN.md) | **Checklist** — 100+ verification items | Reference | Everyone (During operation) |

Japanese edition: [../jp/README_JP.md](../jp/README_JP.md)

---

## Recommended Reading Order

### First-time Readers

1. **Quick Reference** (5 min) — Grasp core concepts
2. **Full Version** (30–40 min) — Deep understanding
3. **Implementation Guide** (as needed) — When implementing
4. **Checklist** (during operation) — For verification

### Implementers

1. **Quick Reference** (5 min) — Overview
2. **Implementation Guide** (20–30 min) — Implementation patterns
3. **Full Version** (reference) — Detailed verification
4. **Checklist** (ongoing) — Implementation validation

### Managers & Decision Makers

1. **Quick Reference** (5 min) — Core concepts
2. **Full Version** Chapters 0–4 only (15 min) — Understanding the problem
3. **Checklist** (reference) — Operational monitoring

---

## Chapter Contents

### Chapter 0: The Zeroth Law
Root cause of all problems — structural collapse through residue discarding.

### Chapter 1: Information Degradation
Semantic vs. structural processing; the nature of discreteness.

### Chapter 2: Boundary Rupture
Vector composition of good intentions; phase transition conditions.

### Chapter 3: Intrusion Protocols
Active authority transfer; the logic of invitation; responsibility attribution.

### Chapter 4: Equations of Collapse
Vector equations; forced cognition; irreversibility.

### Chapter 5: Medical Triage Application
Resource constraints; the resign principle = silence protocol.

### Chapter 6: Enterprise Risks
Human regression mechanisms; timeline despair; prohibition of exploration.

### Chapter 7: Infrastructure Collapse
The cliff between efficiency and collapse; loss of safety margins.

### Chapter 8: Solution Architecture
Sandwich structure; implementation policy; hybrid defense.

---

## Core Principles

```
Resign = Silence

RCA-compliant AI = Silent AI

Information → [Silence] → Human Decision → Logging
```

---

## Critical Implementation Specs

### 1. Silence Protocol

```python
if not possible:
    return "Structurally impossible." + silence()
    # No alternatives, no suggestions, silence
```

### 2. No Exploration

```
Exploration = Boundary crossing attempt = Structural rupture
```

### 3. Responsibility Tracking

```json
{
  "ai_suggestion": null,
  "human_decision": "...",
  "responsibility": "human"
}
```

---

## Related Repository Files

See also the following files in the project root:

- `gate/en/` — Gate Axioms (English)
- `gate/jp/` — Gate Axioms (Japanese)

---

## License

This document follows the [LICENSE](../../LICENSE) in the repository root.

---

## Contributing

Contributions to this definition are accepted via:

1. GitHub Issues — Questions, proposals, bug reports
2. Discussions — Implementation cases, feedback

---

- **GitHub**: https://github.com/M-Tokun/NRA-IDE
- **X (Twitter)**: https://x.com/m_tokuni

---

## Change Log

- **2026-01-27**: v1.0 Initial release — Full version, Quick reference, Implementation guide, Checklist
