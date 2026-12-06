# RULE-03: Coercion Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** A coercion lemma named generically with `coe`, `coeFn`, or an informal target name (e.g., `Subtype.coe_injective`, `ENNReal.coe_injective`, `DFunLike.coeFn_injective`, `SetLike.toSet_injective`) instead of being named after the actual underlying coercion function (`Subtype.val`, `ENNReal.ofNNReal`, `DFunLike.coe`, `SetLike.coe`). Note: `coe` is only compliant when the underlying coercion function itself is literally named `coe`.
- **Subrules:**
  - **03.1:** Coercions are named after the underlying function. This helps to disambiguate when types support several natural coercions, and is motivated by the fact that coercions are reducible. This wasn't the case in Lean 3, and therefore many names are wrong still.

## Non-Compliant
```lean

theorem Subtype.coe_injective {α : Sort*} {p : α → Prop} : ((↑) : {a : α // p a} → α).Injective := sorry -- breaks subrule 03.1 (underlying function is `Subtype.val`)
theorem ENNReal.coe_injective : ((↑) : ℝ≥0 → ℝ≥0∞).Injective := sorry -- breaks subrule 03.1 (underlying function is `ENNReal.ofNNReal`)
theorem DFunLike.coeFn_injective {F α : Sort*} {β : α → Sort*} [DFunLike F α β] :
    ((↑) : F → ∀ a, β a).Injective := sorry -- breaks subrule 03.1 (underlying function is `DFunLike.coe`)
theorem SetLike.toSet_injective {α β : Type*} [SetLike α β] :
    ((↑) : α → Set β).Injective := sorry -- breaks subrule 03.1 (underlying function is `SetLike.coe`)
```

## Mathlib4-Compliant
```lean
-- Named after `Subtype.val`
theorem Subtype.val_injective {α : Sort*} {p : α → Prop} : ((↑) : {a : α // p a} → α).Injective := sorry -- follows subrule 03.1
-- Named after `ENNReal.ofNNReal`
theorem ENNReal.ofNNReal_injective : ((↑) : ℝ≥0 → ℝ≥0∞).Injective := sorry -- follows subrule 03.1
-- Named after `DFunLike.coe`
theorem DFunLike.coe_injective {F α : Sort*} {β : α → Sort*} [DFunLike F α β] :
    ((↑) : F → ∀ a, β a).Injective := sorry -- follows subrule 03.1
-- Named after `SetLike.coe`
theorem SetLike.coe_injective {α β : Type*} [SetLike α β] :
    ((↑) : α → Set β).Injective := sorry -- follows subrule 03.1
```