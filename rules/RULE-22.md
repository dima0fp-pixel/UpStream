# RULE-22: Conjunctions, Disjunctions, and Existentials in Lemma Statements

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Lemma hypotheses stated as conjunctions (`P ∧ Q`) as opposed to separate arguments; public lemma return types stated as conjunctions (`Q ∧ R`) instead of two separate lemmas; lemma hypotheses stated as disjunctions (`S ∨ T`) when splitting into separate lemmas does not cause a combinatorial explosion of similar lemmas; or existential hypotheses and results left unexamined when an implicit witness argument or a definition-plus-lemma pair would yield a cleaner API
- **Subrules:**
  - **22.1:** Conjunction hypotheses — Hypotheses should not be conjunctions, as this typically makes the lemma harder to use.
  - **22.2:** Conjunction return types — Similarly, the return type of a lemma should not be a conjunction, and one should instead prove two lemmas. It is acceptable, however, to prove the two lemmas from a private conjunction lemma if that reduces code duplication.
  - **22.3:** Disjunction hypotheses — In the majority of situations, hypotheses should not be disjunctions, for the same reason. Exceptions can be made when abiding to this rule would result in many very similar lemmas.
  - **22.4:** Existential hypotheses — A similar transformation could be made to existential hypotheses (`example (hV : ∃ i, V i) : W` to `example {i} (hV : V i) : W`). We do not enforce one way or the other because providing `i` explicitly can be harder than proving its existence.
  - **22.5:** Existential results — Finally, an existential result can be turned, using choice, into a definition along with a lemma about that definition. Whether this is a sensible change to make depends on how "canonical" the witness is, and how much more can be proved about it.

## Non-Compliant
```lean
example (hPQ : P ∧ Q) : R := sorry -- breaks subrule 22.1 (split conjunction hypothesis into separate arguments)

example (hP : P) : Q ∧ R := sorry -- breaks subrule 22.2 (split conjunction conclusion into two lemmas)

example (hST : S ∨ T) : U := sorry -- breaks subrule 22.3 (split disjunction hypothesis into two lemmas)
```

## Mathlib4-Compliant
```lean
example (hP : P) (hQ : Q) : R := sorry -- follows subrule 22.1

example (hP : P) : Q := sorry -- follows subrule 22.2
example (hP : P) : R := sorry -- follows subrule 22.2

example (hS : S) : U := sorry -- follows subrule 22.3
example (hT : T) : U := sorry -- follows subrule 22.3

-- Acceptable exception: the alternative would be to write four very similar lemmas
lemma ENNReal.inv_div {a b : ENNReal} (htop : b ≠ ⊤ ∨ a ≠ ⊤) (hzero : b ≠ 0 ∨ a ≠ 0) :
    (a / b)⁻¹ = b / a := sorry -- follows subrule 22.3

example {i : ι} (hV : V i) : W := sorry -- follows subrule 22.4 (optional transformation; `∃ i, V i` is also allowed)
```