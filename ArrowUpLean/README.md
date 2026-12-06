# ArrowUp — Reformalization

This directory contains the beginnings of the main test output of our project- a Mathlib compliant reformalization of **Arrow's Impossibility Theorem**, written with the help of our model.

## Goals

- **Mathlib4 Compliance:** Align all definitions, lemmas, docstrings, and proof structures with official Mathlib4 contribution guidelines.
- **Modular Architecture:** Separate core social choice definitions (preferences, profiles, social welfare functions, IIA, unanimity, dictatorship) from the main impossibility proof so components are reusable across Mathlib.
- **Clean API & Performance:** Maintain semireducible defaults, idiomatic tactic/term-mode proofs, and zero linter warnings.

## Directory Structure

```text
.
├── README.md
├── Defs.lean          # Core definitions (voters, alternatives, profiles, SWFs, axioms)
├── Basic.lean         # Basic API lemmas and helper results
└── ArrowMathlib.lean         # Main proof of Arrow's Impossibility Theorem

