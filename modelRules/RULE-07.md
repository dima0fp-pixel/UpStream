# RULE-07: Structural Lemma Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** An extensionality lemma `(∀ x, f x = g x) → f = g` named something other than `.ext` or omitting the `@[ext]` attribute; `f = g ↔ ∀ x, f x = g x` named something other than `.ext_iff`; `Function.Injective f` lemmas abbreviated instead of using `_injective`; non-constructor `f_inj` lemmas written as unidirectional implications instead of bidirectional `↔` lemmas (often `@[simp]`), or a bidirectional inductive-constructor variant nat something other than `.inj_iff`; `left`/`right` used in an injectivity lemma to refer to the fixed argument instead of the argument that changes; or misnamed induction/recursion principles through swapped `induction` (`Prop` motive) and `rec` (`Sort u`/`Type u` motive) or misuse of `_on`/`On` relative to whether the value precedes the constructions
- **Subrules:**
  - **07.1:** Extensionality — A lemma of the form `(∀ x, f x = g x) → f = g` should be named `.ext`, and labelled with the `@[ext]` attribute. Often this type of lemma can be generated automatically by putting the `@[ext]` attribute on a structure. (However an automatically generated lemma will always be written in terms of the structure projections, and often there is a better statement, e.g. using coercions, that should be written by hand then marked with `@[ext]`.)
  - **07.2:** A lemma of the form `f = g ↔ ∀ x, f x = g x` should be named `.ext_iff`.
  - **07.3:** Injectivity — Where possible, injectivity lemmas should be written in terms of a `Function.Injective f` conclusion which uses the full word `injective`, typically as `f_injective`. The form `injective_f` still appears often in mathlib.
  - **07.4:** A variant should usually be provided as a bidirectional implication, e.g. as `f x = f y ↔ x = y`, which can be obtained from `Function.Injective.eq_iff`. Such lemmas should be named `f_inj` (although if they are in an appropriate namespace `.inj` is good too). Bidirectional injectivity lemmas are often good candidates for `@[simp]`. There are still many unidirectional implications named `inj` in mathlib, and it is reasonable to update and replace these as you come across them. Note however that constructors for inductive types have automatically generated unidirectional implications, named `.inj`, and there is no intention to change this. When such an automatically generated lemma already exists, and a bidirectional lemma is needed, it may be named `.inj_iff`.
  - **07.5:** An injectivity lemma that uses "left" or "right" should refer to the argument that "changes". For example, a lemma with the statement `a - b = a - c ↔ b = c` could be called `sub_right_inj`.
  - **07.6:** Induction and recursion principles — Induction/recursion principles are ways to construct data or proofs for all elements of some type `T`, by providing ways to construct this data or proof in more constrained specific contexts. These principles should be phrased to accept a motive argument, which declares what property we are proving or what data we are constructing for all `T`. When the motive eliminates into `Prop`, it is an induction principle, and the name should contain `induction`. On the other hand, when the motive eliminates into `Sort u` or `Type u`, it is a recursive principle, and the name should contain `rec` instead.
  - **07.7:** Additionally, the name should contain `on` iff in the argument order, the value comes before the constructions:
    - motive eliminates into `Prop`, value first: `T.induction_on`
    - motive eliminates into `Prop`, constructions first: `T.induction`
    - motive eliminates into `Sort u` or `Type u`, value first: `T.recOn`
    - motive eliminates into `Sort u` or `Type u`, constructions first: `T.rec`
    - Variation on these names are acceptable when necessary (e.g. for disambiguation).

## Non-Compliant
```lean
theorem MyHom.eq_of_apply_eq {α β : Type*} {f g : MyHom α β} (h : ∀ x, f x = g x) : f = g := sorry -- breaks subrule 07.1 (should be `.ext` with `@[ext]`)
theorem MyHom.eq_iff_apply_eq {α β : Type*} {f g : MyHom α β} : f = g ↔ ∀ x, f x = g x := sorry -- breaks subrule 07.2

theorem Nat.succ_inj_fun : Function.Injective Nat.succ := sorry -- breaks subrule 07.3 (should use full word `injective`)

theorem neg_inj {G : Type*} [InvolutiveNeg G] {x y : G} (h : -x = -y) : x = y := sorry -- breaks subrule 07.4 (should be bidirectional `↔`, typically `@[simp]`)
theorem Option.some_eq_some {α : Type*} {x y : α} : some x = some y ↔ x = y := sorry -- breaks subrule 07.4 (bidirectional variant alongside auto-generated `.inj` should be `.inj_iff`)

theorem sub_left_inj {G : Type*} [AddGroup G] {a b c : G} : a - b = a - c ↔ b = c := sorry -- breaks subrule 07.5 (`left`/`right` must refer to the changing argument)

theorem MyType.rec_on {motive : MyType → Prop} (x : MyType) (h : ∀ y, motive y) : motive x := sorry -- breaks subrule 07.6 (motive eliminates into `Prop`, so use `induction`)
theorem MyType.induction_on {motive : MyType → Prop} (h : ∀ y, motive y) (x : MyType) : motive x := sorry -- breaks subrule 07.7 (constructions precede value, so omit `_on`)
def MyType.induction.{u} {motive : MyType → Sort u} (x : MyType) (h : ∀ y, motive y) : motive x := sorry -- breaks subrules 07.6 and 07.7 (motive eliminates into `Sort u` and value precedes constructions)
def MyType.recOn.{u} {motive : MyType → Sort u} (h : ∀ y, motive y) (x : MyType) : motive x := sorry -- breaks subrule 07.7 (constructions precede value, so omit `On`)
```

## Mathlib4-Compliant
```lean
@[ext]
theorem MyHom.ext {α β : Type*} {f g : MyHom α β} (h : ∀ x, f x = g x) : f = g := sorry -- follows subrule 07.1
theorem MyHom.ext_iff {α β : Type*} {f g : MyHom α β} : f = g ↔ ∀ x, f x = g x := sorry -- follows subrule 07.2

theorem Nat.succ_injective : Function.Injective Nat.succ := sorry -- follows subrule 07.3

@[simp]
theorem neg_inj {G : Type*} [InvolutiveNeg G] {x y : G} : -x = -y ↔ x = y := sorry -- follows subrule 07.4
@[simp]
theorem Option.some.inj_iff {α : Type*} {x y : α} : some x = some y ↔ x = y := sorry -- follows subrule 07.4

theorem sub_right_inj {G : Type*} [AddGroup G] {a b c : G} : a - b = a - c ↔ b = c := sorry -- follows subrule 07.5

theorem MyType.induction_on {motive : MyType → Prop} (x : MyType) (h : ∀ y, motive y) : motive x := sorry -- follows subrules 07.6 and 07.7
theorem MyType.induction {motive : MyType → Prop} (h : ∀ y, motive y) (x : MyType) : motive x := sorry -- follows subrules 07.6 and 07.7
def MyType.recOn.{u} {motive : MyType → Sort u} (x : MyType) (h : ∀ y, motive y) : motive x := sorry -- follows subrules 07.6 and 07.7
def MyType.rec.{u} {motive : MyType → Sort u} (h : ∀ y, motive y) (x : MyType) : motive x := sorry -- follows subrules 07.6 and 07.7
```