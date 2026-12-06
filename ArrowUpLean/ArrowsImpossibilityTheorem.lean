module
import Mathlib.Data.Fintype.EquivFin
public import Batteries.Tactic.Lint
import Mathlib.Order.Basic


structure TotalPreorder (α : Type*) extends Preorder α where
  le_total : ∀ a b : α, le a b ∨ le b a

namespace TotalPreorder

variable {α : Type*}

/-- Two total preorders are equal iff they induce the same weak preference relation. -/
@[ext]
theorem ext {p q : TotalPreorder α} (h : ∀ a b : α, p.le a b ↔ q.le a b) : p = q := by
  cases p
  cases q
  congr
  exact Preorder.ext h

/-- Strict preference is asymmetric. -/
theorem lt_asymm {p : TotalPreorder α} {a b : α} (h : p.lt a b) : ¬ p.lt b a :=
  @_root_.lt_asymm _ p.toPreorder _ _ h

end TotalPreorder

