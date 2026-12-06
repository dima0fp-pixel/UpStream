# RULE-27: Expressions in Error or Trace Messages and Avoiding `nonrec`

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Interpolated names or expressions in linter, elaborator, or metaprogramming messages printed inline without backticks or without indentation on their own line (`indentD`); or use of the `nonrec` keyword to disambiguate a call that conflicts with a declaration in another namespace instead of explicitly qualifying that declaration with its namespace
- **Subrules:**
  - **27.1:** Expressions in error or trace messages — Inside all printed messages (such as, in linters, custom elaborators or other metaprogrammes), names and interpolated data should either be:
    - inline and surrounded by backticks (e.g., ``m!"`{foo}` must have type `{bar}`"``), or
    - on their own line and indented (via e.g. `indentD`)
  - **27.2:** Avoid `nonrec` — The `nonrec` keyword tells Lean to assume that apparently recursive calls in the declaration body are not actually recursive, and instead look for declarations in other namespaces with the same name. Avoid `nonrec` when the recursive call conflicts with another declaration in a namespace, because then adding the namespace to that declaration is more informative (to both Lean and the user). If it conflicts with a declaration in the root namespace, then both `nonrec` and `_root_.[...]` are acceptable. Sometimes avoiding `nonrec` requires forgoing the use of dot notation within the body of that declaration.

## Non-Compliant
```lean
import Lean

open Lean in
def badMsg (foo bar : Expr) : MessageData :=
  m!"{foo} must have type {bar}" -- breaks subrule 27.1 (interpolated data must be in backticks or indented with `indentD`)

namespace Foo
def helper (n : ℕ) : ℕ := n + 1
end Foo

namespace Bar
open Foo in
nonrec def helper (n : ℕ) : ℕ := -- breaks subrule 27.2 (use `Foo.helper` instead of `nonrec`)
  helper n + 1
end Bar
```

## Mathlib4-Compliant
```lean
import Lean

open Lean in
def goodInlineMsg (foo bar : Expr) : MessageData :=
  m!"`{foo}` must have type `{bar}`" -- follows subrule 27.1 (inline and surrounded by backticks)

open Lean in
def goodIndentedMsg (src tgt f : Expr) : MessageData :=
  m!"Could not find model with corners for domain{indentD src}\n\
    nor codomain{indentD tgt}\nof function{indentD f}" -- follows subrule 27.1 (own line and indented via `indentD`)

namespace Foo
def helper (n : ℕ) : ℕ := n + 1
end Foo

namespace Bar
def helper (n : ℕ) : ℕ := -- follows subrule 27.2 (explicit namespace instead of `nonrec`)
  Foo.helper n + 1
end Bar
```