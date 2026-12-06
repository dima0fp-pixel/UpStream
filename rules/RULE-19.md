# RULE-19: Declaration Layout, Indentation, and Formatting Conventions

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Indented declarations or commands inside a `namespace` or `section`; omitted spaces around `:`, `:=`, or infix operators, or operators placed at the start of the next line; indented multi-line statement continuations by 2 spaces instead of 4, indented proof bodies by 6 spaces instead of 2, or placement of `by` on a new line after `have ... :=`; orphaned parentheses or failure to align multi-line anonymous constructor (`⟨...⟩`) arguments; omitted explicit argument or return types on `def`s; placing `by` on a new line after `have ... :=`; omitted docstrings or 2-space indentation on `structure`/`class` fields; lack of a blank line between multi-line declarations; inlining of long proofs inside definitions instead of using `where finally`; or manual duplication of additive/dual theorems instead of using `@[to_additive]` or `@[to_dual]`
- **Subrules:**
  - **19.1:** Top-level flush-left — All declarations (e.g., `def`, `lemma`, `theorem`, `class`, `structure`, `inductive`, `instance`, etc.) and commands (e.g., `variable`, `open`, `section`, `namespace`, `notation`, etc.) are considered top-level and these words should appear flush-left in the document. In particular, opening a `namespace` or `section` does not result in indenting the contents of that `namespace` or `section`.
  - **19.2:** Operator spacing and line breaks — Use spaces on both sides of `":"`, `":="` or infix operators. Put them before a line break rather than at the beginning of the next line.
  - **19.3:** Multi-line declarations and proofs — After stating the theorem, we indent the lines in the subsequent proof by 2 spaces. If the theorem statement requires multiple lines, indent the subsequent lines by 4 spaces. The proof is still indented only 2 spaces (not 6 = 4 + 2). When providing a proof in tactic mode, the `by` is placed on the line prior to the first tactic; however, `by` should not be placed on a line by itself. In practice this means you will often see `:= by` at the end of a theorem statement. A short declaration can be written on a single line.
  - **19.4:** Multi-line terms, parentheses, and constructors — When a proof term takes multiple arguments, it is sometimes clearer, and often necessary, to put some of the arguments on subsequent lines. In that case, indent each argument. This rule, i.e., indent an additional two spaces, applies more generally whenever a term spans multiple lines. Don't orphan parentheses; keep them with their arguments. When using a constructor taking several arguments in a definition, arguments line up.
  - **19.5:** Explicit types — The type of all arguments of a declaration should be given explicitly, even if Lean can figure out this type information by itself. For the same reason, the return type of all declarations should also be given (Lean enforces this only for theorems).
  - **19.6:** `have` formatting — A `have` can be put on a single line when the justification is short. When the justification is too long, you should put it on the next line, indented by an additional two spaces. When the justification of the `have` uses tactic mode, the `by` should be placed on the same line, regardless of whether the justification spans multiple lines.
  - **19.7:** `structure` and `class` fields — In a `class` or `structure` definition, fields are indented 2 spaces, and moreover each field should have a docstring.
  - **19.8:** Spacing between declarations — Subsequent declarations should be separated by a single line break. Exception is made for groups of similar one-line declarations.
  - **19.9:** Long proofs in definitions — When defining objects that contain long proofs, it is preferred to use `where finally`.
  - **19.10:** `@[to_additive]` and `@[to_dual]` — The `@[to_additive]` and `@[to_dual]` attributes are pieces of automation that respectively generate additive versions of algebraic multiplicative statements and dualised versions of order/category theoretic statements. Where applicable, these attributes should be used over writing the second statement by hand.

## Non-Compliant
```lean
namespace MyNs
  theorem indented_thm : True := trivial -- breaks subrule 19.1 (do not indent inside `namespace`)
end MyNs

theorem bad_spacing (n:ℕ)
    : n = n
    :=
  by -- breaks subrules 19.2 and 19.3 (spaces around `:`, operators before line break, `by` not alone)
  rfl

theorem bad_indent {P : ℕ → Prop} {m : ℕ}
  (h0 : P m) (h1 : ∀ n, m ≤ n → P n → P (n + 1)) : -- breaks subrule 19.3 (statement continuation must be 4 spaces)
      ∀ n, m ≤ n → P n := by
      exact sorry -- breaks subrule 19.3 (proof body must be 2 spaces, not 6)

def BadStatement (n) := ∃ k, n + k = 3 -- breaks subrule 19.5 (argument and return types must be explicit)

example (n k : ℕ) (h : n < k) : n ≠ k :=
  have h1 : n ≠ k :=
    by exact ne_of_lt h -- breaks subrule 19.6 (`by` must stay on the same line as `:=`)
  h1

structure BadPair (α β : Type*) where
    fst : α -- breaks subrule 19.7 (4-space indent instead of 2; missing field docstring)
    snd : β

theorem foo : True :=
  trivial
theorem bar : True := -- breaks subrule 19.8 (missing blank line between multi-line declarations)
  trivial

theorem mul_rotate {G : Type*} [Semigroup G] (a b c : G) : a * b * c = b * c * a := sorry
theorem add_rotate {G : Type*} [AddSemigroup G] (a b c : G) : a + b + c = b + c + a := sorry -- breaks subrule 19.10 (use `@[to_additive]` instead of writing by hand)
```

## Mathlib4-Compliant
```lean
namespace MyNs
theorem flush_left_thm : True := trivial -- follows subrules 19.1 and 19.3
end MyNs

theorem le_induction {P : ℕ → Prop} {m : ℕ}
    (h0 : P m) (h1 : ∀ n, m ≤ n → P n → P (n + 1)) :
    ∀ n, m ≤ n → P n := by -- follows subrules 19.2 and 19.3
  apply Nat.le.rec
  · exact h0
  · exact h1 _

theorem and_comm_ex (p q : Prop) : p ∧ q ↔ q ∧ p :=
  ⟨fun h ↦ ⟨h.2, h.1⟩,
   fun h ↦ ⟨h.2, h.1⟩⟩ -- follows subrule 19.4 (constructor arguments aligned)

def GoodStatement (n : ℕ) : Prop := ∃ k : ℕ, n + k = 3 -- follows subrule 19.5

example (n k : ℕ) (h : n < k) : n ≠ k :=
  have h1 : n ≠ k := by
    exact ne_of_lt h -- follows subrule 19.6
  h1

structure GoodPair (α β : Type*) where
  /-- The first projection. -/
  fst : α -- follows subrule 19.7
  /-- The second projection. -/
  snd : β

theorem foo : True :=
  trivial

theorem bar : True := -- follows subrule 19.8
  trivial

@[simp] theorem one_lt_two : 1 < 2 := by decide -- follows subrule 19.8 (one-line exception)
@[simp] theorem two_lt_three : 2 < 3 := by decide

def restrictFst (a : E') : 𝓢(E × E', F) →L[𝕜] 𝓢(E, F) :=
  compCLMOfAntilipschitz (g := fun x ↦ (x, a)) (K := 1) 𝕜 ?_ ?_
where finally -- follows subrule 19.9
  · sorry
  · sorry

@[to_additive]
theorem mul_rotate {G : Type*} [Semigroup G] (a b c : G) : a * b * c = b * c * a := sorry -- follows subrule 19.10
```