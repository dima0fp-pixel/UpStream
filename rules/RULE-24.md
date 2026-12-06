# RULE-24: Tactic Mode Formatting and Terminal `simp` Calls

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Placement of `by` on its own line or unindented tactic blocks; unfocused subgoals or indented focusing dots (`·`); multi-line `<;>` chains without indentation on the following tactic; multiple tactics chained with semicolons on a single line when not closing a goal or expressing a single short mathematical idea; or squeezed terminal `simp only [...]` calls where an unsqueezed `simp` closes the goal cleanly without performance issues
- **Subrules:**
  - **24.1:** Tactic block placement — When opening a tactic block, `by` is placed at the end of the line preceding the start of the tactic block, but not on its own line. Everything within the tactic block is indented.
  - **24.2:** Focusing dots and `case` — When new goals arise as side conditions or steps, they are indented and preceded by a focusing dot `·` (inserted as `\.`); the dot is not indented. Certain tactics, such as `refine`, can create named subgoals which can be proven in whichever order is desired using `case`. This feature is also useful in aiding readability. However, it is not required to use this instead of the focusing dot (`·`).
  - **24.3:** Tactic combinator `<;>` — Often `t0 <;> t1` is used to execute `t0` and then `t1` on all new goals. Either write the tactics in one line, or indent the following tactic.
  - **24.4:** Single-line tactics and semicolons — For single line tactic proofs (or short tactic proofs embedded in a term), it is acceptable to use `by tac1; tac2; tac3` with semicolons instead of a new line with indentation. In general, you should put a single tactic invocation per line, unless you are closing a goal with a proof that fits entirely on a single line. Short sequences of tactics that correspond to a single mathematical idea can also be put on a single line, separated by semicolons as in `cases bla; clear h` or `induction n; simp` or `rw [foo]; simp_rw [bar]`, but even in these scenarios, newlines are preferred.
  - **24.5:** Closing short goals early — Very short goals can be closed right away using `swap` or `pick_goal` if needed, to avoid additional indentation in the rest of the proof.
  - **24.6:** Squeezing `simp` calls — Unless performance is particularly poor or the proof breaks otherwise, terminal `simp` calls (a `simp` call is terminal if it closes the current goal or is only followed by flexible tactics such as `ring`, `field_simp`, `aesop`) should not be squeezed (replaced by the output of `simp?`).

## Non-Compliant
```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q :=
  by -- breaks subrule 24.1 (`by` must not be on its own line)
  constructor
    · exact hp -- breaks subrule 24.2 (focusing dot `·` must not be indented)
    · exact hq

example (n : ℕ) : n = n := by
  cases n <;>
  rfl -- breaks subrule 24.3 (tactic after `<;>` on a new line must be indented)

example (a b c d : ℕ) (h1 : a = b) (h2 : b = c) (h3 : c = d) : a = d := by
  rw [h1]; rw [h2] -- breaks subrule 24.4 (put a single tactic per line when not closing a goal on one line)
  rw [h3]

example (a : ℕ) : a + 0 + 0 = a := by
  simp only [Nat.add_zero] -- breaks subrule 24.6 (do not squeeze a terminal `simp` call unless needed)
```

## Mathlib4-Compliant
```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by -- follows subrule 24.1
  constructor
  · exact hp -- follows subrule 24.2 (dot unindented, goal body indented)
  · exact hq

example {p q : Prop} (h₁ : p → q) (h₂ : q → p) : p ↔ q := by
  refine ⟨?imp, ?converse⟩ -- follows subrule 24.2 (named subgoals with `case`)
  case converse => exact h₂
  case imp => exact h₁

example (n : ℕ) : n = n := by
  cases n <;>
    rfl -- follows subrule 24.3 (indented after `<;>`)

example (a b : ℕ) (h : a = b) : a = b := by rw [h] -- follows subrule 24.4 (single-line proof)

example (a b c : ℕ) (h1 : a = b) (h2 : b = c) : a = c := by -- follows subrule 24.4 (one tactic per line)
  rw [h1]
  rw [h2]

example (a : ℕ) : a + 0 + 0 = a := by
  simp -- follows subrule 24.6 (unsqueezed terminal `simp`)
```