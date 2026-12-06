Markdown
# RULE-20: Instances and Numeric Projections

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Structure terms or typeclass instances defined with enclosing braces (`:= { ... }`) instead of `where` syntax; manually unpacked fields of an existing parent instance instead of using `__ := instParent` inside `where`; use of numeric projections (`.1`, `.2`, `.3`, etc.) on general structures or classes instead of named projections (triggering the numeric projection linter); or use of numeric projections on a custom structure without tagging it with `@[allow_numeric_proj]`
- **Subrules:**
  - **20.1:** `where` syntax for instances and structures — When providing terms of structures or instances of classes, the `where` syntax should be used to avoid the need for enclosing braces.
  - **20.2:** Reusing existing instances — If there is already an instance `instBot`, then one can write `instance instOrderBot : OrderBot ℕ where __ := instBot; bot_le := Nat.zero_le`.
  - **20.3:** Numeric projections discouraged — Labelling these projections using numbers is discouraged in Mathlib, since in general such numbering conveys no mathematical meaning. Accordingly, there is a linter warning users who write `φ.3` to replace it with `φ.invFun`.
  - **20.4:** Exceptions and `@[allow_numeric_proj]` — We make an exception to this rule for several basic structures: for example, although `p.fst` is perfectly accepted, we also accept `p.1` in the case of products. The list of structures for which we accept numeric projections is:
    - `Prod`
    - `PProd`
    - `Sigma`
    - `PSigma`
    - `And`
    - `Iff`
    Users willing to define a new structure allowing its projections to be labelled numerically, hence disabling the linter for the structure at hand, can do so by adding the attribute `@[allow_numeric_proj]` to their definition.

## Non-Compliant
```lean
instance instOrderBot : OrderBot ℕ := { -- breaks subrule 20.1 (use `where` syntax instead of braces)
  bot := 0
  bot_le := Nat.zero_le
}

example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] (φ : X ≃ₜ Y) :
    Continuous φ.invFun :=
  φ.3 -- breaks subrule 20.3 (use named projection instead of numeric projection)
```

## Mathlib4-Compliant
```lean
instance instOrderBot : OrderBot ℕ where -- follows subrule 20.1
  bot := 0
  bot_le := Nat.zero_le

instance instOrderBot' : OrderBot ℕ where -- follows subrules 20.1 and 20.2
  __ := instBot
  bot_le := Nat.zero_le

example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] (φ : X ≃ₜ Y) :
    Continuous φ.invFun :=
  φ.continuous_invFun -- follows subrule 20.3

example {α β : Type*} (p : α × β) : α :=
  p.1 -- follows subrule 20.4 (`Prod` is an allowed exception)

@[allow_numeric_proj]
structure MyPair (α β : Type*) where -- follows subrule 20.4 (explicitly opts into numeric projections)
  /-- The first component. -/
  fst : α
  /-- The second component. -/
  snd : β
```