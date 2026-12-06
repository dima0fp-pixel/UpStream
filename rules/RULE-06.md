# RULE-06: Variable Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** Non-standard variable names used for common mathematical objects (such as `T`/`U` instead of `α`/`β` for generic types, `a` instead of `x` for elements of a generic type, `P`/`Q` instead of `a`/`b` for propositions, `A`/`B` instead of `s`/`t` for sets, `l₁`/`l₂` instead of `s`/`t` for lists, `x`/`y`/`z` instead of `m`/`n`/`k` for natural numbers or `i`/`j`/`k` for integers, or non-`h` names for assumptions); or generic Greek letters (`α`, `β`) used for types with mathematical structure instead of standard uppercase mathematical notation (`G` for a group, `R` for a ring, `K` or `𝕜` for a field, `E` for a vector space)
- **Subrules:**
  - **06.1:** Variable conventions for universes, generic types, and logic:
    - `u, v, w, ...` for universes
    - `α, β, γ, ...` for generic types
    - `a, b, c, ...` for propositions
    - `x, y, z, ...` for elements of a generic type
    - `h, h₁, ...` for assumptions
    - `p, q, r, ...` for predicates and relations
  - **06.2:** Variable conventions for collections and numbers:
    - `s, t, ...` for lists
    - `s, t, ...` for sets
    - `m, n, k, ...` for natural numbers
    - `i, j, k, ...` for integers
  - **06.3:** Types with a mathematical content are expressed with the usual mathematical notation, often with an upper case letter (G for a group, R for a ring, K or 𝕜 for a field, E for a vector space, ...). This convention is not followed in older files, where greek letters are used for all types. 

## Non-Compliant
```lean
def applyFun.{k, l} {T : Type k} {U : Type l} (f : T → U) (a : T) : U := f a -- breaks subrule 06.1 (universes should be `u, v`; generic types `α, β`; element `x`)

theorem not_or_of_not_of_not {P Q : Prop} (assump₁ : ¬P) (assump₂ : ¬Q) : ¬(P ∨ Q) := sorry -- breaks subrule 06.1 (propositions should be `a, b`; assumptions `h₁, h₂`)

theorem mem_inter_of_mem_of_mem {α : Type*} {A B : Set α} {a : α} (h₁ : a ∈ A) (h₂ : a ∈ B) : a ∈ A ∩ B := sorry -- breaks subrules 06.1 and 06.2 (sets should be `s, t`; element `x`)

theorem forall_mem_append {α : Type*} {P : α → Prop} {l₁ l₂ : List α} : (∀ a ∈ l₁ ++ l₂, P a) ↔ (∀ a ∈ l₁, P a) ∧ (∀ a ∈ l₂, P a) := sorry -- breaks subrules 06.1 and 06.2 (predicate should be `p`; lists `s, t`; element `x`)

theorem Nat.add_left_comm (x y z : ℕ) : x + (y + z) = y + (x + z) := sorry -- breaks subrule 06.2 (natural numbers should be `m, n, k`)
theorem Int.add_left_comm (x y z : ℤ) : x + (y + z) = y + (x + z) := sorry -- breaks subrule 06.2 (integers should be `i, j, k`)

theorem mul_one {α : Type*} [Group α] (x : α) : x * 1 = x := sorry -- breaks subrule 06.3 (group should be `G`)
theorem zero_mul {α : Type*} [Ring α] (x : α) : 0 * x = 0 := sorry -- breaks subrule 06.3 (ring should be `R`)
theorem inv_inv {α : Type*} [Field α] (x : α) : x⁻¹⁻¹ = x := sorry -- breaks subrule 06.3 (field should be `K` or `𝕜`)
theorem zero_smul {α β : Type*} [Field α] [AddCommGroup β] [Module α β] (x : β) : (0 : α) • x = 0 := sorry -- breaks subrule 06.3 (field should be `K` or `𝕜`; vector space `E`)
```

## Mathlib4-Compliant
```lean
def applyFun.{u, v} {α : Type u} {β : Type v} (f : α → β) (x : α) : β := f x -- follows subrule 06.1

theorem not_or_of_not_of_not {a b : Prop} (h₁ : ¬a) (h₂ : ¬b) : ¬(a ∨ b) := sorry -- follows subrule 06.1

theorem mem_inter_of_mem_of_mem {α : Type*} {s t : Set α} {x : α} (h₁ : x ∈ s) (h₂ : x ∈ t) : x ∈ s ∩ t := sorry -- follows subrules 06.1 and 06.2

theorem forall_mem_append {α : Type*} {p : α → Prop} {s t : List α} : (∀ x ∈ s ++ t, p x) ↔ (∀ x ∈ s, p x) ∧ (∀ x ∈ t, p x) := sorry -- follows subrules 06.1 and 06.2

theorem Nat.add_left_comm (m n k : ℕ) : m + (n + k) = n + (m + k) := sorry -- follows subrule 06.2
theorem Int.add_left_comm (i j k : ℤ) : i + (j + k) = j + (i + k) := sorry -- follows subrule 06.2

theorem mul_one {G : Type*} [Group G] (x : G) : x * 1 = x := sorry -- follows subrules 06.1 and 06.3
theorem zero_mul {R : Type*} [Ring R] (x : R) : 0 * x = 0 := sorry -- follows subrules 06.1 and 06.3
theorem inv_inv {K : Type*} [Field K] (x : K) : x⁻¹⁻¹ = x := sorry -- follows subrules 06.1 and 06.3
theorem zero_smul {K E : Type*} [Field K] [AddCommGroup E] [Module K E] (x : E) : (0 : K) • x = 0 := sorry -- follows subrules 06.1 and 06.3
```