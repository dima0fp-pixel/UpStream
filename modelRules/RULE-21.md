# RULE-21: Hypotheses, Binders, and Anonymous Functions

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Arguments placed to the right of the colon in universal quantifiers (`∀`) or implications (`→`) when the proof starts by introducing those variables (rather than pattern-matching); omitted spaces after binders or omitted explicit binder types; or anonymous functions written with disallowed `λ` notation instead of `fun ... ↦` (or `·` for very simple functions)
- **Subrules:**
  - **21.1:** Hypotheses Left of Colon — Generally, having arguments to the left of the colon is preferred over having arguments in universal quantifiers or implications, if the proof starts by introducing these variables. Note that pattern-matching does not count as the proof starting by introducing variables.
  - **21.2:** Binders — Use a space after binders. Also, the binder type should generally be written explicitly, even if Lean doesn't need this information.
  - **21.3:** Anonymous functions — Lean has several nice syntax options for declaring anonymous functions. For very simple functions, one can use the centered dot as the function argument, as in `(· ^ 2)` to represent the squaring function. However, sometimes it is necessary to refer to the arguments by name (e.g., if they appear in multiple places in the function body). The Lean default for this is `fun x => x * x`, but the `↦` arrow (inserted with `\mapsto`) is also valid. In mathlib the pretty printer displays `↦`, and we slightly prefer this in the source as well. The lambda notation `λ x ↦ x * x`, while syntactically valid, is disallowed in mathlib in favor of the `fun` keyword.

## Non-Compliant
```lean
example (n : ℝ) : 1 < n → 0 < n := fun h ↦ by linarith -- breaks subrule 21.1 (place hypothesis left of colon)
example : ∀ (n : ℕ), 0 ≤ n := Nat.zero_le -- breaks subrule 21.1 (place argument left of colon)

example : ∀α, ∀x, ∃y, y = x := -- breaks subrule 21.2 (missing spaces after binders and omitted binder types)
  fun α x ↦ Exists.intro x rfl

def square : ℕ → ℕ := λ x ↦ x * x -- breaks subrule 21.3 (`λ` is disallowed; use `fun` or `·`)
```

## Mathlib4-Compliant
```lean
example (n : ℝ) (h : 1 < n) : 0 < n := by linarith -- follows subrule 21.1
example (n : ℕ) : 0 ≤ n := Nat.zero_le n -- follows subrule 21.1

lemma zero_le : ∀ n : ℕ, 0 ≤ n -- follows subrule 21.1 (pattern-matching exception)
  | 0 => le_rfl
  | n + 1 => add_nonneg (zero_le n) zero_le_one

example : ∀ α : Type, ∀ x : α, ∃ y : α, y = x := -- follows subrule 21.2
  fun (α : Type) (x : α) ↦ Exists.intro x rfl

def square : ℕ → ℕ := (· ^ 2) -- follows subrule 21.3 (centered dot for simple function)
def square' : ℕ → ℕ := fun x ↦ x * x -- follows subrule 21.3 (`fun ... ↦` when argument is named)
```