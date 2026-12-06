# RULE-02: Order and Lattice Symbol Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** `≥` or `>`used in theorem statements instead of `≤` or `<`; swapped occurrences of `≤`/`<` named with `le`/`lt` instead of `ge`/`gt`; `ge`/`gt`not used to match the argument order of `=`/`≠`, or to describe a swapped `≤`/`<` relation, or when the second argument is more variable; or lattice operations named with non-standard words (`join`, `meet`, `supr`, `infi`) instead of Mathlib's lattice names (`sup`, `inf`, `iSup`, `iInf`, `bot`, `top`)
- **Subrules:**
  - **02.1:** Lattices — `<`: `lt / gt`; `≤` (`\le`): `le / ge`; `⊔` (`\sup`): `sup` (a binary operator); `⊓` (`\inf`): `inf` (a binary operator); `⨆` (`\supr`): `iSup / biSup / ciSup` (c for "conditionally complete"); `⨅` (`\infi`): `iInf / biInf / ciInf` (c for "conditionally complete"); `⊥` (`\bot`): `bot`; `⊤` (`\top`): `top`.
  - **02.2:** The symbols ≤ and < have a special naming convention. In mathlib, we almost always use ≤ and < instead of ≥ and >, so we can use both le/lt and ge/gt for naming ≤ and < (except for cases in 02.3–02.6, where we use ge/gt). 
  - **02.3:** ge/gt are used if the arguments to ≤ or < appear in different orders. We use le/lt for the first occurrence of ≤/< in the theorem name, and then ge/gt indicates that the arguments are swapped.
  - **02.4:** ge/gt are used to match the argument order of another relation, such as = or ≠.
  - **02.5:** ge/gt are used to describe the ≤ or < relation with its arguments swapped.
  - **02.6:** ge/gt are used if the second argument to ≤ or < is 'more variable'.


## Non-Compliant
```lean
variable {α : Type*}

theorem join_comm [SemilatticeSup α] (a b : α) : a ⊔ b = b ⊔ a := sorry -- breaks subrule 02.1

theorem lt_iff_le_not_ge [Preorder α] {a b : α} : b > a ↔ b ≥ a ∧ ¬a ≥ b := sorry -- breaks subrule 02.2

theorem lt_iff_le_not_le [Preorder α] {a b : α} : a < b ↔ a ≤ b ∧ ¬b ≤ a := sorry -- breaks subrule 02.3
theorem not_le_of_lt [Preorder α] {a b : α} (h : a < b) : ¬b ≤ a := sorry -- breaks subrule 02.3
theorem LT.lt.not_le [Preorder α] {a b : α} (h : a < b) : ¬b ≤ a := sorry -- breaks subrule 02.3

theorem Eq.le [Preorder α] {a b : α} (h : a = b) : b ≤ a := sorry -- breaks subrule 02.4
theorem ne_of_lt [Preorder α] {a b : α} (h : b < a) : a ≠ b := sorry -- breaks subrule 02.4

theorem le_trans_swap [Preorder α] {a b c : α} : b ≤ a → c ≤ b → c ≤ a := sorry -- breaks subrule 02.5

theorem le_of_forall_lt [LinearOrder α] {a b : α} (H : ∀ (c : α), a < c → b < c) : b ≤ a := sorry -- breaks subrule 02.6
```

## Mathlib4-Compliant
```lean
variable {α : Type*}

theorem sup_comm [SemilatticeSup α] (a b : α) : a ⊔ b = b ⊔ a := sorry -- follows subrule 02.1

theorem lt_iff_le_not_ge [Preorder α] {a b : α} : a < b ↔ a ≤ b ∧ ¬b ≤ a := sorry -- follows subrules 02.2 and 02.3
theorem not_le_of_gt [Preorder α] {a b : α} (h : a < b) : ¬b ≤ a := sorry -- follows subrules 02.2 and 02.3
theorem LT.lt.not_ge [Preorder α] {a b : α} (h : a < b) : ¬b ≤ a := sorry -- follows subrules 02.2 and 02.3

theorem Eq.ge [Preorder α] {a b : α} (h : a = b) : b ≤ a := sorry -- follows subrules 02.2 and 02.4
theorem ne_of_gt [Preorder α] {a b : α} (h : b < a) : a ≠ b := sorry -- follows subrules 02.2 and 02.4

theorem ge_trans [Preorder α] {a b c : α} : b ≤ a → c ≤ b → c ≤ a := sorry -- follows subrules 02.2 and 02.5

theorem le_of_forall_gt [LinearOrder α] {a b : α} (H : ∀ (c : α), a < c → b < c) : b ≤ a := sorry -- follows subrules 02.2 and 02.6
```