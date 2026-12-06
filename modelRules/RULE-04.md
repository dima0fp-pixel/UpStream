# RULE-04: Dot Notation and Namespace Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** Flat `snake_case` names used (`and_intro`, `iff_mp`, `and_symm`, `eq_trans`, `le_trans_lt`) instead of dot notation (`And.intro`, `Iff.mp`, `And.symm`, `Eq.trans`, `LE.trans_lt`) for logical connective intro/elim/destruct rules or lemmas where projection notation is useful (including non-inductive types like `LE` and `LT`); or lowercased namespace prefix of `UpperCamelCase` logical connectives (`and.left`, `eq.symm` instead of `And.left`, `Eq.symm`)
- **Subrules:**
  - **04.1:** Dots are used for namespaces, and also for automatically generated names like recursors, eliminators and structure projections. They can also be introduced manually, for example, where projector notation is useful. Thus they are used in all of the following situations.
  - **04.2:** Since And is a (binary function into) Prop, it is UpperCamelCased according to the naming conventions, and so its namespace is And.*. This may seem at odds with the dictionary ∧ --> and but because upper camel case types get lower camel cased when they appear in names of theorems, the dictionary is still valid in general. The same applies to Or, Iff, Not, Eq, HEq, Ne, etc.
  - **04.3:** Intro, elim, and destruct rules for logical connectives, whether they are automatically generated or not: `And.intro`, `And.elim`, `And.left`, `And.right`, `Or.inl`, `Or.inr`, `Or.intro_left`, `Or.intro_right`, `Iff.intro`, `Iff.elim`, `Iff.mp`, `Iff.mpr`, `Not.intro`, `Not.elim`, `Eq.refl`, `Eq.rec`, `Eq.subst`, `HEq.refl`, `HEq.rec`, `HEq.subst`, `Exists.intro`, `Exists.elim`, `True.intro`, `False.elim`.
  - **04.4:** Places where projection notation is useful, for example: `And.symm`, `Or.symm`, `Or.resolve_left`, `Or.resolve_right`, `Eq.symm`, `Eq.trans`, `HEq.symm`, `HEq.trans`, `Iff.symm`, `Iff.refl`.
  - **04.5:** It is useful to use dot notation even for types which are not inductive types. For instance: `LE.trans`, `LT.trans_le`, `LE.trans_lt` should be used.

## Non-Compliant
```lean
theorem and.left {a b : Prop} (h : a ∧ b) : a := sorry -- breaks subrule 04.2
theorem eq.symm {α : Sort*} {x y : α} (h : x = y) : y = x := sorry -- breaks subrule 04.2

theorem and_intro {a b : Prop} (ha : a) (hb : b) : a ∧ b := sorry -- breaks subrules 04.1 and 04.3
theorem iff_mp {a b : Prop} (h : a ↔ b) : a → b := sorry -- breaks subrules 04.1 and 04.3
theorem exists_elim {α : Sort*} {p : α → Prop} {b : Prop} (h₁ : ∃ x, p x) (h₂ : ∀ x, p x → b) : b := sorry -- breaks subrules 04.1 and 04.3

theorem and_symm {a b : Prop} (h : a ∧ b) : b ∧ a := sorry -- breaks subrules 04.1 and 04.4
theorem or_resolve_left {a b : Prop} (h : a ∨ b) (ha : ¬a) : b := sorry -- breaks subrules 04.1 and 04.4
theorem eq_trans {α : Sort*} {x y z : α} (h₁ : x = y) (h₂ : y = z) : x = z := sorry -- breaks subrules 04.1 and 04.4

theorem le_trans_le {α : Type*} [Preorder α] {x y z : α} (h₁ : x ≤ y) (h₂ : y ≤ z) : x ≤ z := sorry -- breaks subrules 04.1 and 04.5
theorem lt_trans_le {α : Type*} [Preorder α] {x y z : α} (h₁ : x < y) (h₂ : y ≤ z) : x < z := sorry -- breaks subrules 04.1 and 04.5
theorem le_trans_lt {α : Type*} [Preorder α] {x y z : α} (h₁ : x ≤ y) (h₂ : y < z) : x < z := sorry -- breaks subrules 04.1 and 04.5
```

## Mathlib4-Compliant
```lean
theorem And.left {a b : Prop} (h : a ∧ b) : a := sorry -- follows subrules 04.1, 04.2, and 04.3
theorem Eq.symm {α : Sort*} {x y : α} (h : x = y) : y = x := sorry -- follows subrules 04.1, 04.2, and 04.4

theorem And.intro {a b : Prop} (ha : a) (hb : b) : a ∧ b := sorry -- follows subrules 04.1, 04.2, and 04.3
theorem Iff.mp {a b : Prop} (h : a ↔ b) : a → b := sorry -- follows subrules 04.1, 04.2, and 04.3
theorem Exists.elim {α : Sort*} {p : α → Prop} {b : Prop} (h₁ : ∃ x, p x) (h₂ : ∀ x, p x → b) : b := sorry -- follows subrules 04.1, 04.2, and 04.3

theorem And.symm {a b : Prop} (h : a ∧ b) : b ∧ a := sorry -- follows subrules 04.1, 04.2, and 04.4
theorem Or.resolve_left {a b : Prop} (h : a ∨ b) (ha : ¬a) : b := sorry -- follows subrules 04.1, 04.2, and 04.4
theorem Eq.trans {α : Sort*} {x y z : α} (h₁ : x = y) (h₂ : y = z) : x = z := sorry -- follows subrules 04.1, 04.2, and 04.4

theorem LE.trans {α : Type*} [Preorder α] {x y z : α} (h₁ : x ≤ y) (h₂ : y ≤ z) : x ≤ z := sorry -- follows subrules 04.1 and 04.5
theorem LT.trans_le {α : Type*} [Preorder α] {x y z : α} (h₁ : x < y) (h₂ : y ≤ z) : x < z := sorry -- follows subrules 04.1 and 04.5
theorem LE.trans_lt {α : Type*} [Preorder α] {x y z : α} (h₁ : x ≤ y) (h₂ : y < z) : x < z := sorry -- follows subrules 04.1 and 04.5
```