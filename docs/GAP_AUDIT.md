--On the Lean community's *1000+ Theorems* list, `Q33481` (Arrow's Impossibility Theorem) still links to an external Lean 3 development (`asouther4/lean-social-choice`) rather than a `mathlib4` integrated formalisation.
--Looking at the simplest currently avaliable proof of Arrow's impossibility theorem by Chih Cheng Liang *(Liang, 2026)*, one can clearly see why a functional Lean 4 formalisation doesn't guarantee a Mathlib contribution.
Looking just at the first 30 lines of Liang's proof:

```Lean

/-! ## Preorder'

A total preorder over candidates `α`, representing an individual's preference ranking.
-/
variable {α : Type}

-- ANCHOR: Preorder
/-- A total preorder: reflexive, transitive, and total. -/
structure Preorder' (α : Type) where
  le : α → α → Prop
  refl : ∀ a, le a a
  trans : ∀ a b c, le a b → le b c → le a c
  total : ∀ a b, le a b ∨ le b a
-- ANCHOR_END: Preorder`

-- ANCHOR: StrictPref
/-- Strict preference: `a` is strictly preferred to `b` iff `a ≤ b` but not `b ≤ a`. -/
@[simp]
def Preorder'.lt (p : Preorder' α) (a b : α) : Prop :=
  p.le a b ∧ ¬p.le b a
-- ANCHOR_END: StrictPref
```
### GAP 1 (minor) : Hardcoded Universe Level (RULE-02) and Publishing markup (RULE- 09).
The key variable α is defined to belong to Type 0 in the following line:
`variable {α : Type}`
Mathlib requires strictly universe-polymorphic `{α : Type*}` variables.
--*Required refactor*  Use `variable {α : Type*}` and regard α with according broader generality throughout the proof.
Additionally, publication `-- ANCHOR:` / `-- ANCHOR_END:` markers appear in the code, and must be deleted as they do not comply with Mathlib format etiquette.

### GAP 2 : Reinvented Total Preorder 
--Mathlib rejects this because it already provides similar ordering axioms in 'Mathlib.Order.Basic'. A Mathlib contribution must plug in to Mathlib's lemma ecosystem to avoid integration issues.
--*Required refactor* One must replace `Preorder' α` with Mathlib's built-in `Preorder α` + `IsTotal α (· ≤ ·)` 

### GAP 3 : Reinvented Strict order
--Just like Total preorder, Mathlib already has a nuilt in strict `lt` and the code must be reformed to use it.
--*Required refactor* One must use the standard `≤` and `<` from `Preorder`itself in setting up `Preorder α` + `IsTotal α (· ≤ ·)`

Some issue here might seem more trivial than others, but the point is that they are not obvious for someone who does not know Mathlib's many rules by heart. Technological assistance proves of great help in finding and resolving these issues. Here must come in arrowUP.

###References
-- Chih Cheng Liang (2026). *Arrow's Impossibility Theorem in Lean 4* [GitHub repository]. https://github.com/ChihChengLiang/arrow
-- Ning Neil Yu (2012). *A one-shot proof of Arrow's impossibility theorem*. Economic Theory, 50(2), 523–525.
