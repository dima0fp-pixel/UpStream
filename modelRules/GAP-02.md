# GAP-02: Reinvented Core Structures and Parallel Foundations

- **Category:** Integration
- **Source:** GAP Audit (`Tarski.lean`, `Arrow (1).lean`, `Hartogs (1).lean`, `inf_ramsey (1).lean`, `riemann_sphere (1).lean`, `SylvesterChvatal (1).lean`)
- **Code Smell:** Local clones of standard Mathlib structures (`Preorder'`, `rset'`, custom `lift_on`, ad-hoc inductive closure predicates) defined instead of reusing Mathlib's canonical hierarchy; derived operations (`Preorder'.lt`) and basic API lemmas (`lt_trans`, `fst_snd_eq`, `forall_const_and_distrib`) redefined and reproved from scratch; top-level theorems built on an external foundational stack (`Foundation.FirstOrder`, `Ray.*`, `LeanCamCombi.MetricBetween`) disconnected from Mathlib; or bridge lemmas connecting a new abstraction to Mathlib's native equivalent omitted or left as `sorry`
- **Subrules:**
  - **02.1:** Reuse Mathlib's canonical mathematical structures and typeclasses (e.g. `Preorder`, `IsTotal`, `Finset.powersetCard`, `ClosureOperator`, `Projectivization`, `FirstOrder.Language`) rather than defining private clones.
  - **02.2:** Reuse Mathlib's derived operations and standard API lemmas (e.g. `<` and `lt_trans` from `Preorder`, `Quotient.liftOn'`, `Prod.mk.eta`, `forall_and`) instead of redefining or reproving them locally.
  - **02.3:** State public definitions and theorems directly over Mathlib's native foundational hierarchy rather than leaving them isolated on an external foundational library.
  - **02.4:** When a specialized intermediate abstraction is genuinely justified (such as a metric-betweenness line closure), integrate it with Mathlib's existing abstractions (e.g. `ClosureOperator`, `Sbtw ℝ`, `affineSpan`) via explicit, proved bridge lemmas.

## Non-Compliant
```lean
-- breaks subrule 02.1 (reinvents Mathlib's `Preorder` and `IsTotal`)
structure Preorder' (α : Type*) where
  le : α → α → Prop
  refl : ∀ a, le a a
  trans : ∀ a b c, le a b → le b c → le a c
  total : ∀ a b, le a b ∨ le b a

-- breaks subrule 02.2 (redefines strict order and reproves basic order API)
def Preorder'.lt {α : Type*} (p : Preorder' α) (a b : α) : Prop :=
  p.le a b ∧ ¬ p.le b a

lemma Preorder'.lt_trans {α : Type*} {p : Preorder' α} {a b c : α}
    (h₁ : p.lt a b) (h₂ : p.lt b c) : p.lt a c := sorry

-- breaks subrule 02.1 (reinvents `Finset.powersetCard`)
def rset' {α : Type*} (r : ℕ) (m : Finset α) : Set (Finset α) :=
  {x : Finset α | x.card = r ∧ ∀ t ∈ x, t ∈ m}

-- breaks subrule 02.2 (reproves Mathlib's `Prod.mk.eta`)
theorem fst_snd_eq {A B : Type*} (p : A × B) : (p.fst, p.snd) = p := rfl

-- breaks subrules 02.1 and 02.4 (ad-hoc inductive closure with no `ClosureOperator` or affine bridge)
inductive GenerateLine {V : Type*} [MetricSpace V] (s : Set V) : Set V
  | basic {x : V} : x ∈ s → GenerateLine s x
  | extend_out (u v w : V) : GenerateLine s u → GenerateLine s v → sbtw u v w → GenerateLine s w
  | extend_in (u v w : V) : GenerateLine s u → GenerateLine s v → sbtw u w v → GenerateLine s w

-- breaks subrule 02.3 (isolated on external `LO.FirstOrder` stack instead of `FirstOrder.Language`)
theorem undefinability_of_truth :
    ¬ ∃ τ : LO.FirstOrder.Semisentence ℒₒᵣ 1, ∀ σ : LO.FirstOrder.Sentence ℒₒᵣ,
      ℕ ⊧ₘ σ ↔ ℕ ⊧ₘ τ/[⌜σ⌝] := sorry
```

## Mathlib4-Compliant
```lean
-- follows subrules 02.1 and 02.2 (reuses Mathlib's `Preorder`, `IsTotal`, `<`, and `lt_trans`)
abbrev TotalPreorder (α : Type*) := { p : Preorder α // @IsTotal α p.le }

example {α : Type*} (p : TotalPreorder α) {a b c : α} :
    letI : Preorder α := p.1
    a < b → b < c → a < c :=
  fun h₁ h₂ => lt_trans h₁ h₂

-- follows subrule 02.1 (reuses Mathlib's `Finset.powersetCard`)
example {α : Type*} (r : ℕ) (m : Finset α) : Finset (Finset α) :=
  m.powersetCard r

-- follows subrule 02.2 (reuses Mathlib's `Prod.mk.eta` directly)
example {A B : Type*} (p : A × B) : (p.fst, p.snd) = p :=
  Prod.mk.eta

-- follows subrules 02.1 and 02.4 (exposes a `ClosureOperator` and bridges to Mathlib's `affineSpan`)
def metricLineClosure (V : Type*) [MetricSpace V] : ClosureOperator (Set V) := sorry

theorem metricLineClosure_pair_eq_affineSpan {n : ℕ} {a b : EuclideanSpace ℝ (Fin n)} :
    metricLineClosure _ {a, b} = (affineSpan ℝ ({a, b} : Set _) : Set _) := sorry

-- follows subrule 02.3 (stated over Mathlib's native `FirstOrder.Language`)
open FirstOrder Language in
theorem undefinability_of_truth (L : Language) [L.Structure ℕ]
    (code : L.Sentence → ℕ) :
    ¬ ∃ τ : L.Formula (Fin 1), ∀ σ : L.Sentence,
      (ℕ ⊨ σ) ↔ Formula.Realize τ ![code σ] := sorry
```