# RULE-23: Calculational Proofs (`calc`) Formatting Conventions

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Placement of `calc` on the same line as the first expression or on a line by itself instead of at the end of the line prior to the indented calculation; misaligned relation symbols (`=`, `≤`, etc.) across consecutive `calc` lines; or `_` continuation placeholders that are not left-justified
- **Subrules:**
  - **23.1:** Placement of `calc` and alignment — As with `by`, the `calc` keyword should be placed on the line prior to the start of the calculation, with the calculation indented. Whichever relations are involved (e.g., `=` or `≤`) should be aligned from one line to the next. The underscores `_` used as placeholders for terms indicating the continuation of the calculation should be left-justified.
  - **23.2:** Justifications and first-line layout — It is not necessary to align the `:=` symbols, but it is preferrable if the expressions are short enough. The terms on either side of the first relation can either go on one line or separate lines, which may be decided by the size of the expressions.

## Non-Compliant
```lean
theorem reverse_reverse_bad : ∀ (l : List α), List.reverse (List.reverse l) = l
  | []     => rfl
  | a :: l =>
    calc List.reverse (List.reverse (a :: l)) = List.reverse (List.reverse l ++ [a]) := by rw [List.reverse_cons] -- breaks subrule 23.1 (`calc` should be on the line prior to the calculation)
      _ = List.reverse [a] ++ List.reverse (List.reverse l) := List.reverse_append _ _ -- breaks subrule 23.1 (`=` is not aligned with the first `=`, and `_` is not left-justified with the start of the calculation)
    _   = List.reverse [a] ++ l := by rw [reverse_reverse_bad l] -- breaks subrule 23.1 (`=` misaligned)
    _ = a :: l := rfl
```

## Mathlib4-Compliant
```lean
-- Style 1: accommodates longer expressions
theorem reverse_reverse : ∀ (l : List α), List.reverse (List.reverse l) = l
  | []     => rfl
  | a :: l => calc -- follows subrule 23.1 (`calc` on prior line, calculation indented)
    List.reverse (List.reverse (a :: l))
      = List.reverse (List.reverse l ++ [a]) := by rw [List.reverse_cons] -- follows subrules 23.1 and 23.2
    _ = List.reverse [a] ++ List.reverse (List.reverse l) := List.reverse_append _ _ -- follows subrule 23.1 (`_` left-justified, `=` aligned)
    _ = List.reverse [a] ++ l := by rw [reverse_reverse l]
    _ = a :: l := rfl

-- Style 2: interchangeable lines (useful for editing)
theorem reverse_reverse' : ∀ (l : List α), List.reverse (List.reverse l) = l
  | []     => rfl
  | a :: l => calc
        List.reverse (List.reverse (a :: l)) -- follows subrule 23.2
    _ = List.reverse (List.reverse l ++ [a]) := by rw [List.reverse_cons] -- follows subrule 23.1
    _ = List.reverse [a] ++ List.reverse (List.reverse l) := List.reverse_append _ _
    _ = List.reverse [a] ++ l := by rw [reverse_reverse' l]
    _ = a :: l := rfl

-- Style 3: short expressions with aligned `:=`
open List in
theorem reverse_reverse'' : ∀ (l : List α), reverse (reverse l) = l
  | []     => rfl
  | a :: l => calc
    reverse (reverse (a :: l)) = reverse (reverse l ++ [a])         := by rw [reverse_cons]
    _                          = reverse [a] ++ reverse (reverse l) := reverse_append _ _
    _                          = reverse [a] ++ l                   := by rw [reverse_reverse'' l]
    _                          = a :: l                             := rfl
```