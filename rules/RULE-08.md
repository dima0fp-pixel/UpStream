# RULE-08: Predicates and `Prop`-Valued Class Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** A standard predicate added as a suffix instead of a prefix (`Icc_isClosed` instead of `isClosed_Icc`); exception predicates analogous to suffixed atoms (`_injective`, `_surjective`, `_bijective`, `_monotone`, `_antitone`, `_strictMono`, `_strictAnti`) added as prefixes instead of suffixes; `_left`/`_right` used before a suffixed predicate to refer to the fixed argument rather than the varying argument (`mul_right_monotone` for `Monotone (· * a)`); omitted `Is` prefix on a noun-phrase `Prop`-valued class (`TopologicalRing` instead of `IsTopologicalRing`); or awkward `Is` phrase used instead of `Has` when a predicate refers to auxiliary data (`IsCompactlySupportedFunction` instead of `HasCompactSupport`)
- **Subrules:**
  - **08.1:** Most predicates should be added as prefixes. E.g. `IsClosed (Icc a b)` should be called `isClosed_Icc`, not `Icc_isClosed`.
  - **08.2:** Some widely used predicates don't follow 08.1. Those are the predicates that are analogous to an atom already suffixed by the naming convention:
    - We use `_inj` for `f a = f b ↔ a = b`, so we also use `_injective` for `Injective f`, `_surjective` for `Surjective f`, `_bijective` for `Bijective f`, etc.
    - We use `_mono` for `a ≤ b → f a ≤ f b` and `_anti` for `a ≤ b → f b ≤ f a`, so we also use `_monotone` for `Monotone f`, `_antitone` for `Antitone f`, `_strictMono` for `StrictMono f`, `_strictAnti` for `StrictAnti f`, etc.
  - **08.3:** Predicates as suffixes can be preceded by either `_left` or `_right` to signify that a binary operation is left- or right-monotone. For example, `mul_left_monotone : Monotone (· * a)` proves left-monotonicity of multiplication and not monotonicity of left-multiplication.
  - **08.4:** `Prop`-valued classes — If the class is a noun (or noun phrase) then its name should begin with `Is` (e.g. `IsTopologicalRing`). If however it is an adjective then its name does not need to begin with `Is` (e.g. `Normal` or `IsNormal`).
  - **08.5:** If the predicate is referring to data other than the explicit argument, then the prefix `Has` may be used instead of the prefix `Is`, if that sounds more natural (e.g. `Filter.HasBasis`, `Function.HasLeftInverse`, `HasLimit`, `HasCompactSupport`).

## Non-Compliant
```lean
theorem Icc_isClosed {α : Type*} [TopologicalSpace α] [Preorder α] [OrderClosedTopology α] {a b : α} :
    IsClosed (Set.Icc a b) := sorry -- breaks subrule 08.1 (predicates are prefixes by default)

theorem strictMono_succ : StrictMono Nat.succ := sorry -- breaks subrule 08.2 (`_strictMono` is a suffixed exception)
theorem bijective_id {α : Type*} : Function.Bijective (id : α → α) := sorry -- breaks subrule 08.2 (`_bijective` is a suffixed exception)

theorem mul_right_monotone {R : Type*} [Semiring R] [PartialOrder R] [IsOrderedRing R] {a : R} (ha : 0 ≤ a) :
    Monotone (· * a) := sorry -- breaks subrule 08.3 (`(· * a)` is left-monotonicity of multiplication, so use `_left`)

class TopologicalRing (R : Type*) [Ring R] [TopologicalSpace R] : Prop where -- breaks subrule 08.4 (noun phrase `Prop`-valued class should begin with `Is`)
  continuous_add : Continuous fun p : R × R ↦ p.1 + p.2

def IsCompactlySupportedFunction {X G : Type*} [TopologicalSpace X] [Zero G] (f : X → G) : Prop := sorry -- breaks subrule 08.5 (prefer `Has` for predicates referring to auxiliary data)
```

## Mathlib4-Compliant
```lean
theorem isClosed_Icc {α : Type*} [TopologicalSpace α] [Preorder α] [OrderClosedTopology α] {a b : α} :
    IsClosed (Set.Icc a b) := sorry -- follows subrule 08.1

theorem Nat.succ_strictMono : StrictMono Nat.succ := sorry -- follows subrule 08.2
theorem Function.id_bijective {α : Type*} : Function.Bijective (id : α → α) := sorry -- follows subrule 08.2

theorem mul_left_monotone {R : Type*} [Semiring R] [PartialOrder R] [IsOrderedRing R] {a : R} (ha : 0 ≤ a) :
    Monotone (· * a) := sorry -- follows subrule 08.3

class IsTopologicalRing (R : Type*) [Ring R] [TopologicalSpace R] : Prop where -- follows subrule 08.4
  continuous_add : Continuous fun p : R × R ↦ p.1 + p.2

class Subgroup.Normal {G : Type*} [Group G] (H : Subgroup G) : Prop where -- follows subrule 08.4 (adjective does not require `Is`)
  conj_mem : ∀ n, n ∈ H → ∀ g : G, g * n * g⁻¹ ∈ H

def HasCompactSupport {X G : Type*} [TopologicalSpace X] [Zero G] (f : X → G) : Prop := sorry -- follows subrule 08.5
```