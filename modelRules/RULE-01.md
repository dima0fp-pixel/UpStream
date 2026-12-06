# RULE-01: Casing Conventions by Return Type

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** A `structure`, `class`, `inductive` type, or `Prop`-valued predicate named in `snake_case` or `lowerCamelCase`; a `theorem` or `lemma` named in `UpperCamelCase`; or acronyms like `IIA` / `LE` broken into mixed case (`iIA`); a data function or data field written in `UpperCamelCase` or `snake_case`; a `type` named in `UpperCamelCase` left capitalized inside a `theorem` named in `snake_case` 
- **Subrules:**
  - **01.1:** Terms of Props (e.g. proofs, theorem names) use snake_case.
  - **01.2:** Props and Types (or Sort) (inductive types, structures, classes) are in UpperCamelCase. There are some rare exceptions: some fields of structures are currently wrongly lower-cased (see the example for the class LT below).
  - **01.3:** Functions are named the same way as their return values (e.g. a function of type A → B → C is named as though it is a term of type C).
  - **01.4:** All other terms of Types (basically anything else) are in lowerCamelCase.
  - **01.5:** When something named with UpperCamelCase is part of something named with snake_case, it is referenced in lowerCamelCase.
  - **01.6:** Acronyms like LE are written upper-/lowercase as a group, depending on what the first character would be.
  - **01.7:** Naming rules apply to fields of a structure or constructors of an inductive type in the same way.

## Non-Compliant
```lean
structure one_hom (M : Type _) (N : Type _) [One M] [One N] where --breaks subrule 01.2
  ToFun : M → N --breaks subrules 01.3, 01.4 and 01.7
  mapOne : ToFun 1 = 1 --breaks subrule 01.1 via subrule 01.7

class hPow (α : Type u) (β : Type v) (γ : Type w) where -- breaks subrule 01.2
  HPow : α → β → γ -- breaks subrules 01.3, 01.4, and 01.7
theorem NeZero_Iff {R : Type _} [Zero R] {n : R} : neZero n ↔ n ≠ 0 := sorry --breaks subrules 01.1, 01.2 via 01.3, and 01.5

class lT (α : Type u) where -- breaks subrules 01.2 and 01.6
  lt : α → α → Prop
```

## Mathlib4-Compliant
```lean
structure OneHom (M : Type _) (N : Type _) [One M] [One N] where
  toFun : M → N -- follows subrule 01.4 via subrule 01.3 and subrule 01.7
  map_one' : toFun 1 = 1 -- follows subrule 01.1 via subrule 01.7

class HPow (α : Type u) (β : Type v) (γ : Type w) where
  hPow : α → β → γ -- follows subrule 01.3 via subrule 01.6; note that subrule 01.5 does not apply
theorem neZero_iff {R : Type _} [Zero R] {n : R} : NeZero n ↔ n ≠ 0 := sorry --follows subrules 01.1 and 01.5

class LT (α : Type u) where -- follows subrules 01.2 and 01.6
  lt : α → α → Prop -- rare legacy exception to subrule 01.2. Follows subrule 01.6
```