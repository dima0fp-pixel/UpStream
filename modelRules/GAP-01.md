# GAP-01: Universe Monomorphism

- **Category:** Integration
- **Source:** GAP Audit (`Arrow (1).lean`, `Hartogs (1).lean`, `inf_ramsey (1).lean`)
- **Code Smell:** Carrier, index, or codomain parameters pinned to `Type` (`Type 0`) instead of `Type*` or explicit universe variables (`Type u`); unrelated type parameters forced into the same universe level; helper lemmas written over `Type*` while top-level theorems drop back to `Type`; or `Type _` placeholders silently collapsed to `Type 0` by a monomorphic helper structure
- **Subrules:**
  - **01.1:** Quantify carrier, index, and codomain types over arbitrary universes using `Type*` (or explicit `universe u v` with `Type u`, `Type v`) rather than pinning them to `Type` (`Type 0`).
  - **01.2:** Assign independent universe levels to unrelated type parameters (e.g. `{A : Type u} {B : Type v}` or `{A B : Type*}`) rather than forcing them into a single shared universe unnecessarily.
  - **01.3:** Preserve universe polymorphism consistently from helper lemmas through public definitions and top-level theorems; do not restrict a public theorem to `Type` when its dependencies generalize to `Type*`.
  - **01.4:** Avoid intermediate structures or auxiliary definitions that silently force a downstream `Type _` parameter to unify with `Type 0` when the mathematical argument is universe-independent.

## Non-Compliant
```lean
variable {α : Type} -- breaks subrule 01.1

structure Preorder' (α : Type) where -- breaks subrule 01.1
  le : α → α → Prop

def Profile (α : Type _) (N : ℕ) := Fin N → Preorder' α -- breaks subrule 01.4 (`Type _` collapses to `Type 0`)

lemma infinite_pigeonhole {α β : Type*} (f : α → Set β) (s : Set α)
    (hs : s.Finite) (hb : (⋃ a ∈ s, f a).Infinite) :
    ∃ a ∈ s, (f a).Infinite := sorry

theorem ramsey_r {α : Type} (K : Finset α) {r : ℕ} {M₁ : Set ℕ} -- breaks subrules 01.1 and 01.3
    (hM₁ : M₁.Infinite) (c : Finset ℕ → α)
    (h : ∀ e : Finset ℕ, (e : Set ℕ) ⊆ M₁ → e.card = r → c e ∈ K) :
    ∃ M₂ ⊆ M₁, M₂.Infinite ∧ ∃ col ∈ K,
      ∀ e : Finset ℕ, (e : Set ℕ) ⊆ M₂ → e.card = r → c e = col := sorry

theorem ContinuousOn.isClosed_le {A B : Type} [TopologicalSpace A] [TopologicalSpace B] -- breaks subrules 01.1 and 01.2
    [Preorder B] [OrderClosedTopology B] {s : Set A} {f g : A → B}
    (sc : IsClosed s) (fc : ContinuousOn f s) (gc : ContinuousOn g s) :
    IsClosed {x | x ∈ s ∧ f x ≤ g x} := sorry
```

## Mathlib4-Compliant
```lean
universe u v

variable {α : Type*} -- follows subrule 01.1

structure TotalPreorder (α : Type u) where -- follows subrule 01.1
  le : α → α → Prop

def Profile (α : Type u) (N : ℕ) := Fin N → TotalPreorder α -- follows subrules 01.1 and 01.4

lemma infinite_pigeonhole {α : Type u} {β : Type v} (f : α → Set β) (s : Set α) -- follows subrules 01.1 and 01.2
    (hs : s.Finite) (hb : (⋃ a ∈ s, f a).Infinite) :
    ∃ a ∈ s, (f a).Infinite := sorry

theorem ramsey_r {α : Type*} (K : Finset α) {r : ℕ} {M₁ : Set ℕ} -- follows subrules 01.1 and 01.3
    (hM₁ : M₁.Infinite) (c : Finset ℕ → α)
    (h : ∀ e : Finset ℕ, (e : Set ℕ) ⊆ M₁ → e.card = r → c e ∈ K) :
    ∃ M₂ ⊆ M₁, M₂.Infinite ∧ ∃ col ∈ K,
      ∀ e : Finset ℕ, (e : Set ℕ) ⊆ M₂ → e.card = r → c e = col := sorry

theorem ContinuousOn.isClosed_le {A : Type u} {B : Type v} [TopologicalSpace A] -- follows subrules 01.1 and 01.2
    [TopologicalSpace B] [Preorder B] [OrderClosedTopology B] {s : Set A} {f g : A → B}
    (sc : IsClosed s) (fc : ContinuousOn f s) (gc : ContinuousOn g s) :
    IsClosed {x | x ∈ s ∧ f x ≤ g x} := sorry
```