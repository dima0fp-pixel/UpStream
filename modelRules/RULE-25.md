# RULE-25: Performance Profiling, Transparency, and API Design

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Unbenchmarked PRs that add new classes, instances, or `simp` lemmas, change imports, create new definitions, turn `def`s into `abbrev`s, or perform nontrivial refactors; unjustified use of `abbrev` (reducible) instead of semireducible `def`; use of irreducible definitions instead of a `structure` wrapper when sealing an API boundary; use of `irreducible_def` without documented profiling necessity; or reliance on `erw` or extra `rfl` after `simp`/`rw` instead of providing the missing API lemmas
- **Subrules:**
  - **25.1:** Profiling for performance — When contributing to mathlib, authors should be aware of the performance impacts of their contributions. The Lean FRO maintains benchmarking infrastructure which can be accessed by commenting `!bench` on a PR. Authors should assure that their contributions do not cause significant performance regressions. In particular, if the PR touches significant components of the language like adding new classes, instances, or `simp` lemmas, changing imports, creating new definitions, or turning `def`s into `abbrev`s, then authors should benchmark their changes proactively. Nontrivial refactor PRs, in particular should be benchmarked and any significant negative results must be explained during the review process.
  - **25.2:** Default semireducible transparency — `def` by default creates semireducible definitions and `abbrev` creates reducible (and `@[inline]`) definitions. When designing definitions, an author should give thought to the transparency level of definitions. Consider how exposing the underlying term of your definition will affect instance search and simplification. The default for mathlib is that definitions should be semireducible unless there is a good reason otherwise which should be clearly articulated in the PR description.
  - **25.3:** Sealed API boundaries (`structure` wrappers) — If the API boundary is meant to be completely sealed, using a type synonym of the form `structure myDef where underlying : underlyingTerm` is the library convention in place of irreducible definitions. These structure wrappers are intended for types that are equivalent to an existing type but are clearly mathematically semantically distinct, e.g. `Option` and `WithTop`.
  - **25.4:** Blocking kernel unfolding (`irreducible_def`) — The kernel does not have an analogous notion of transparency so its rules for unfolding are different. There are situations where an author wants to block unfolding in the kernel as well. Mathlib provides a command `irreducible_def` for this. This should be used only when there is a documented necessity from profiling.
  - **25.5:** Missing API (`erw` and extra `rfl`) — Use of `erw` or `rfl` after tactics like `simp` or `rw` that operate at reducible transparency is an indication that there is missing API. Add the necessary lemmas to the API to avoid this.
  
## Non-Compliant
```lean
abbrev MyNatWrapper : Type := ℕ -- breaks subrule 25.2 (use semireducible `def` by default unless justified)

@[irreducible]
def SealedNat : Type := ℕ -- breaks subrule 25.3 (use a `structure` wrapper instead of `@[irreducible]`)

-- Used without documented profiling necessity:
irreducible_def fastHelper (n : ℕ) : ℕ := n + 1 -- breaks subrule 25.4

def MyNat : Type := ℕ
instance : Add MyNat := inferInstanceAs (Add ℕ)
instance : Zero MyNat := inferInstanceAs (Zero ℕ)

example (x : MyNat) : x + 0 = x := by
  erw [Nat.add_zero] -- breaks subrule 25.5 (`erw` indicates missing API for `MyNat`)
```

## Mathlib4-Compliant
```lean
def MyNat : Type := ℕ -- follows subrule 25.2 (semireducible by default)

instance : Add MyNat := inferInstanceAs (Add ℕ) -- follows subrule 25.2 (explicitly transfer instances)
instance : Zero MyNat := inferInstanceAs (Zero ℕ)

@[simp]
lemma myNat_add_zero (x : MyNat) : x + 0 = x := -- follows subrules 25.2 and 25.5 (recycle API lemmas)
  Nat.add_zero x

structure SealedNat where -- follows subrule 25.3 (`structure` wrapper for a sealed API boundary)
  /-- The underlying natural number. -/
  underlying : ℕ
```