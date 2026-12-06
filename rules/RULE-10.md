# RULE-10: Groups vs. Groups with Zero Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** A lemma for a structure mixing multiplication and zero (e.g. rings, fields, `DivisionRing`, `GroupWithZero`) named with the exact same name as the multiplicative `Group`/`Monoid` lemma when the name does not mention `zero` (or a derived atom like `nonneg`, `pos`, `nonpos`, `neg`), instead of disambiguating it with the `₀` suffix (e.g. `inv_eq_self₀`)
- **Subrules:**
  - **10.1:** We have three main series of lemmas about algebraic structures: (1) lemmas involving `*`, `1`, ... (multiplicative groups/monoids); (2) lemmas involving `+`, `0`, ... (additive groups/monoids, usually obtained by additivising series 1); and (3) lemmas mixing both (rings, fields, groups/monoids with zero). Series 1 and 3 are prone to clash for lemma names. In cases where the series 3 name doesn't mention `zero` (or a derived name atom, like `nonneg`, `pos`, `nonpos`, `neg`), it will likely conflict with the series 1 name. To disambiguate, we suffix the series 3 name with `₀`.

## Non-Compliant
```lean
theorem inv_eq_self {K : Type*} [DivisionRing K] {a : K} : a⁻¹ = a ↔ a = -1 ∨ a = 0 ∨ a = 1 := sorry -- breaks subrule 10.1 (clashes with the `Group` lemma `inv_eq_self`; suffix with `₀`)
theorem mul_inv_cancel_of_ne {G₀ : Type*} [GroupWithZero G₀] {a : G₀} (ha : a ≠ 0) : a * a⁻¹ = 1 := sorry -- breaks subrule 10.1 (series 3 name does not mention `zero`, so disambiguate with `₀` as `mul_inv_cancel₀`)
```

## Mathlib4-Compliant
```lean
theorem inv_eq_self {G : Type*} [Group G] [IsMulTorsionFree G] {a : G} : a⁻¹ = a ↔ a = 1 := sorry -- follows subrule 10.1 (series 1: multiplicative group)
theorem inv_eq_self₀ {K : Type*} [DivisionRing K] {a : K} : a⁻¹ = a ↔ a = -1 ∨ a = 0 ∨ a = 1 := sorry -- follows subrule 10.1 (series 3: disambiguated with `₀`)
theorem mul_inv_cancel₀ {G₀ : Type*} [GroupWithZero G₀] {a : G₀} (ha : a ≠ 0) : a * a⁻¹ = 1 := sorry -- follows subrule 10.1 (series 3: disambiguated with `₀`)
```