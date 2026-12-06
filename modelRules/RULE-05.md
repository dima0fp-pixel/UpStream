# RULE-05: Axiomatic and Descriptive Theorem Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** Verbose conclusion-based names written instead of standard axiomatic names (`comm`, `assoc`, `refl`, `trans`, `asymm`, `mul_left_cancel`, `inj`, `def`); axiomatic arithmetic/logical operations inside a dot namespace (`Mul.comm`, `And.assoc`) or failure to namespace connective intro/elim and relation axioms (`and_intro`, `eq_refl`); redundant suffixes when a prefix suffices (`neg_neg_eq_self`); infix operations written in prefix order (`mul_neg_neg` instead of `neg_mul_neg`); omitting `of` or reversed hypothesis order (`C_of_B_of_A` instead of `C_of_A_of_B`); `zero_lt`/`nonzero` written instead of `pos`/`ne_zero`, or `neZero` used without the `NeZero` typeclass; failure to use `left`/`right` for directional variants; keeping a namespace prefix when the definition name is unambiguous (`continuous_prod_fst`) or snake-casing of an ambiguous namespace prefix (`map_nat_cast` instead of `map_natCast`)
- **Subrules:**
  - **05.1:** Some theorems are described using axiomatic names, rather than describing their conclusions: `def` (for unfolding a definition), `refl`, `irrefl`, `symm`, `trans`, `antisymm`, `asymm`, `congr`, `comm`, `assoc`, `left_comm`, `right_comm`, `mul_left_cancel`, `mul_right_cancel`, `inj` (injective).
  - **05.2:** Common "axiomatic" properties of an operation like conjunction or disjunction are put in a namespace that begins with the name of the operation. In particular, this includes intro and elim operations for logical connectives, and properties of relations.
  - **05.3:** We do not do this for axiomatic logical and arithmetic operations.
  - **05.4:** For the most part, we still rely on descriptive names. Often the name of theorem simply describes the conclusion. If only a prefix of the description is enough to convey the meaning, the name may be made even shorter.
  - **05.5:** When an operation is written as infix, the theorem names follow suit. For example, we write neg_mul_neg rather than mul_neg_neg to describe the pattern -a * -b.
  - **05.6:** Sometimes, to disambiguate the name of theorem or better convey the intended reference, it is necessary to describe some of the hypotheses. The word "of" is used to separate these hypotheses. The hypotheses are listed in the order they appear, not reverse order. For example, the theorem A → B → C would be named C_of_A_of_B.
  - **05.7:** Sometimes abbreviations or alternative descriptions are easier to work with. For example, we use pos, neg, nonpos, nonneg rather than zero_lt, lt_zero, le_zero, and zero_le. Note that we do not use nonzero in place of ne_zero or zero_ne. Also note that, following the general naming convention, neZero specifically refers to the NeZero typeclass.
  - **05.8:** Conventions 05.1 - 05.7 are not perfect. They cannot distinguish compound expressions up to associativity, or repeated occurrences in a pattern. For that, we make do as best we can. For example, a + b - b = a could be named either add_sub_self or add_sub_cancel.
  - **05.9:** Sometimes the word "left" or "right" is helpful to describe variants of a theorem.
  - **05.10:** When referring to a namespaced definition in a lemma name not in the same namespace, the definition should have its namespace removed. If the definition name is unambiguous without its namespace, it can be used as is. Else, the namespace is prepended back to it in lowerCamelCase. This is to ensure that _-separated strings in a lemma name correspond to a definition name or connective.

## Non-Compliant
```lean
theorem eq_of_mul_eq_mul_left {G : Type*} [Group G] {a b c : G} (h : a * b = a * c) : b = c := sorry -- breaks subrule 05.1

theorem and_intro {a b : Prop} (ha : a) (hb : b) : a ∧ b := sorry -- breaks subrule 05.2
theorem eq_refl {α : Sort*} (a : α) : a = a := sorry -- breaks subrule 05.2

theorem Mul.comm {M : Type*} [CommMagma M] (a b : M) : a * b = b * a := sorry -- breaks subrule 05.3
theorem And.assoc {a b c : Prop} : (a ∧ b) ∧ c ↔ a ∧ (b ∧ c) := sorry -- breaks subrule 05.3

theorem neg_neg_eq_self {G : Type*} [InvolutiveNeg G] (a : G) : - -a = a := sorry -- breaks subrule 05.4

theorem mul_neg_neg {R : Type*} [Ring R] (a b : R) : -a * -b = a * b := sorry -- breaks subrule 05.5

theorem lt_from_le_and_ne {α : Type*} [PartialOrder α] {a b : α} (h₁ : a ≤ b) (h₂ : a ≠ b) : a < b := sorry -- breaks subrule 05.6
theorem add_lt_add_of_le_of_lt {n m k l : ℕ} (h₁ : n < m) (h₂ : k ≤ l) : n + k < m + l := sorry -- breaks subrule 05.6 (hypotheses listed in reverse order)

theorem mul_zero_lt {a b : ℝ} (ha : 0 < a) (hb : 0 < b) : 0 < a * b := sorry -- breaks subrule 05.7
theorem pos_of_nonzero {n : ℕ} (h : n ≠ 0) : 0 < n := sorry -- breaks subrule 05.7
theorem pos_of_neZero {n : ℕ} (h : n ≠ 0) : 0 < n := sorry -- breaks subrule 05.7 (`neZero` is reserved for the `NeZero` typeclass)

theorem Nat.add_le_add_first {a b : ℕ} (h : a ≤ b) (c : ℕ) : c + a ≤ c + b := sorry -- breaks subrule 05.9

theorem continuous_prod_fst {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] :
    Continuous (Prod.fst : X × Y → X) := sorry -- breaks subrule 05.10 (unambiguous namespace should be removed)
theorem map_nat_cast {R S : Type*} [Semiring R] [Semiring S] (f : R →+* S) (n : ℕ) :
    f (n : R) = n := sorry -- breaks subrule 05.10 (ambiguous namespace must be prepended in lowerCamelCase)
```

## Mathlib4-Compliant
```lean
theorem mul_left_cancel {G : Type*} [Group G] {a b c : G} (h : a * b = a * c) : b = c := sorry -- follows subrules 05.1 and 05.3

theorem And.intro {a b : Prop} (ha : a) (hb : b) : a ∧ b := sorry -- follows subrule 05.2
theorem Eq.refl {α : Sort*} (a : α) : a = a := sorry -- follows subrules 05.1 and 05.2

theorem mul_comm {M : Type*} [CommMagma M] (a b : M) : a * b = b * a := sorry -- follows subrules 05.1 and 05.3
theorem and_assoc {a b c : Prop} : (a ∧ b) ∧ c ↔ a ∧ (b ∧ c) := sorry -- follows subrules 05.1 and 05.3

theorem neg_neg {G : Type*} [InvolutiveNeg G] (a : G) : - -a = a := sorry -- follows subrule 05.4

theorem neg_mul_neg {R : Type*} [Ring R] (a b : R) : -a * -b = a * b := sorry -- follows subrule 05.5

theorem lt_of_le_of_ne {α : Type*} [PartialOrder α] {a b : α} (h₁ : a ≤ b) (h₂ : a ≠ b) : a < b := sorry -- follows subrule 05.6
theorem add_lt_add_of_lt_of_le {n m k l : ℕ} (h₁ : n < m) (h₂ : k ≤ l) : n + k < m + l := sorry -- follows subrule 05.6

theorem mul_pos {a b : ℝ} (ha : 0 < a) (hb : 0 < b) : 0 < a * b := sorry -- follows subrule 05.7
theorem pos_of_ne_zero {n : ℕ} (h : n ≠ 0) : 0 < n := sorry -- follows subrules 05.6 and 05.7
theorem pos_of_neZero {n : ℕ} [NeZero n] : 0 < n := sorry -- follows subrules 05.6 and 05.7

theorem Nat.add_le_add_left {a b : ℕ} (h : a ≤ b) (c : ℕ) : c + a ≤ c + b := sorry -- follows subrule 05.9

theorem continuous_fst {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] :
    Continuous (Prod.fst : X × Y → X) := sorry -- follows subrule 05.10
theorem map_natCast {R S : Type*} [Semiring R] [Semiring S] (f : R →+* S) (n : ℕ) :
    f (n : R) = n := sorry -- follows subrule 05.10
```