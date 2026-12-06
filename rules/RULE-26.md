# RULE-26: Whitespace, Delimiters, Empty Lines, Normal Forms, and Comments

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Use of `$` instead of `<|` in Mathlib; missing space after `←` in `rw`, `simp`, or `do` notation, or missing space between a tactic name and its arguments; blank lines left inside a declaration body; non-normal forms used in theorem statements or conclusions (such as `⊥ < x` in hypotheses or `x ≠ ⊥` in conclusions instead of `x ≠ ⊥` in hypotheses and `⊥ < x` in conclusions); or misused comment delimiters (`/- -/` instead of `/-! -/` for section headers, or indented continuation lines in `/-- -/` docstrings)
- **Subrules:**
  - **26.1:** Whitespace and delimiters (`<|` and `|>`) — Lean is whitespace-sensitive, and in general we opt for a style which avoids delimiting code. Similarly, sometimes parentheses can be avoided by judicious use of the `<|` operator (or its cousin `|>`). Note: while `$` is a synonym for `<|`, its use in mathlib is disallowed in favor of `<|` for consistency as well as because of the symmetry with `|>`.
  - **26.2:** Spacing around `←` and tactics — When using the tactics `rw` or `simp` there should be a space after the left arrow `←`. For instance `rw [← add_comm a b]` or `simp [← and_or_left]`. (There should also be a space between the tactic name and its arguments, as in `rw [h]`.) This rule applies the `do` notation as well: `do return (← f) + (← g)`.
  - **26.3:** Empty lines inside declarations — Empty lines inside declarations are discouraged and there is a linter that enforces that they are not present. This helps maintaining a uniform code style throughout all of mathlib. You are however encouraged to add comments to your code: even a short sentence communicates much more than an empty line in the middle of a proof ever will!
  - **26.4:** Normal forms — In general, we try to settle on one standard form, called the normal form, and use it both in statements and conclusions of theorems. In the above examples, this would be `s.Nonempty` (which gives access to dot notation) and `(a : Option α)`. Often, `simp` lemmas will be registered to convert the other equivalent forms to the normal form.
  - **26.5:** Bottom/top normal-form exception (`≠ ⊥` vs `⊥ <`) — In types with a bottom element, it is equivalent to require `hlt : ⊥ < x` or `hne : x ≠ ⊥`, and it is not clear which one would be better as a normal form since both have their pros and cons. An analogous situation occurs with `hlt : x < ⊤` and `hne : x ≠ ⊤` in types with a top element. Since it is very easy to convert from `hlt` to `hne` (by using `hlt.ne` or `hlt.ne'` depending on the direction we want) while the other conversion is more lengthy, we use `hne` in assumptions of theorems (as this is the easier assumption to check), and `hlt` in conclusions of theorems (as this is the more powerful result to use). A common usage of this rule is with naturals, where `⊥ = 0`.
  - **26.6:** Comments — Use module doc delimiters `/-! -/` to provide section headers and separators since these get incorporated into the auto-generated docs, and use `/- -/` for more technical comments (e.g. TODOs and implementation notes) or for comments in proofs. Use `--` for short or in-line comments. Documentation strings for declarations are delimited with `/-- -/`. When a documentation string for a declaration spans multiple lines, do not indent subsequent lines.

## Non-Compliant
```lean
example (a b : ℕ) (h : a = b) : b = a :=
  Eq.symm $ h -- breaks subrule 26.1 (`$` is disallowed in favor of `<|`)

example (a b : ℕ) (h : a = b) : b = a := by
  rw[←h] -- breaks subrule 26.2 (missing space after `rw` and after `←`)

example (a b : ℕ) (h : a = b) : a = b := by
  have h' : a = b := h

  exact h' -- breaks subrule 26.3 (empty line inside a declaration)

example {n : ℕ} (hn : 0 < n) : n + 1 ≠ 0 := -- breaks subrule 26.5 (use `n ≠ 0` in assumptions and `0 < n + 1` in conclusions)
  Nat.succ_ne_zero n

/-- First line of docstring.
  Indented second line. -/ -- breaks subrule 26.6 (do not indent subsequent lines of a `/-- -/` docstring)
def badDoc (n : ℕ) : ℕ := n
```

## Mathlib4-Compliant
```lean
example {x y : ℝ} (hxy : x ≤ y) (h : ∀ ε > 0, y - ε ≤ x) : x = y :=
  le_antisymm hxy <| le_of_forall_pos_le_add <| by -- follows subrule 26.1 (`<|` instead of `$`)
    intro ε hε
    have := h ε hε
    linarith

example (a b : ℕ) (h : a = b) : b = a := by
  rw [← h] -- follows subrule 26.2 (space after `rw` and after `←`)

example (a b : ℕ) (h : a = b) : a = b := by
  -- Use a comment instead of an empty line to separate steps.
  have h' : a = b := h -- follows subrule 26.3 (no empty lines inside declarations)
  exact h'

example {n : ℕ} (hn : n ≠ 0) : 0 < n + 1 := -- follows subrule 26.5 (`≠ 0` in assumption, `0 <` in conclusion)
  Nat.succ_pos n

/-- First line of docstring.
Unindented second line. -/ -- follows subrule 26.6
def goodDoc (n : ℕ) : ℕ := n
```