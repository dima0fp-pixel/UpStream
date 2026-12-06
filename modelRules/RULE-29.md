# RULE-29: PR Title, Description, and Commit Message Format

- **Category:** PR / Commit
- **Source of subrules:** https://leanprover-community.github.io/contribute/commit.html
- **Code Smell:** PR titles omitting a valid `<type>` prefix, including the `Mathlib/` directory prefix in `<optional-scope>`, capitalizing the first letter of `<subject>`, using past tense, or ending `<subject>` with a period; PR descriptions missing the `---` separator before `<dependencies>`, omitting motivation or contrast with previous behavior in `<body>`, failing to document breaking changes or `Closes #...` references in `<footer>`, or listing dependent PRs outside `- [ ] depends on: #XXXX` checkbox format
- **Subrules:**
  - **29.1:** PR title format — The PR title will become the first line of the commit message. It should have the following format: `<type>(<optional-scope>): <subject>`.
  - **29.2:** Allowed `<type>` values — `<type>` is:
    - `feat` (feature)
    - `fix` (bug fix)
    - `doc` (documentation)
    - `style` (formatting, missing semicolons, ...)
    - `refactor`
    - `test` (when adding missing tests)
    - `chore` (maintain)
    - `perf` (performance improvement, optimization, ...)
    - `ci` (for changes to github workflows, other automation)
  - **29.3:** `<optional-scope>` — `<optional-scope>` is a name of module or a directory which contains changed modules. This is not necessary to include, but may be useful if the `<subject>` is insufficient. The `Mathlib` directory prefix is always omitted.
  - **29.4:** `<subject>` constraints — `<subject>` has the following constraints:
    - use imperative, present tense: "change" not "changed" nor "changes"
    - do not capitalize the first letter
    - no dot(`.`) at the end
  - **29.5:** PR description structure and `<body>` — The PR description contains two parts, separated by `---`. Only the first part will be appended to the commit message when the PR is merged. `<body>` has the following constraints:
    - just as in `<subject>`, use imperative, present tense
    - include motivation for the change and contrast with previous behavior
  - **29.6:** `<footer>` and `<dependencies>` — `<footer>` is optional and may contain two items:
    - Breaking changes: All breaking changes have to be mentioned in footer with the description of the change, justification and migration notes
    - Referencing issues: Closed bugs should be listed on a separate line in the footer prefixed with "Closes" keyword like this: `Closes #123, #456`
    - `<dependencies>` if this PR depends on others, they should be listed in checkbox format, i.e., `[ ] depends on: #XXXX`

## Non-Compliant
```text
# breaks subrules 29.3 and 29.4 (`Mathlib/` prefix included, capitalized subject, past tense, trailing period)
feat(Mathlib/Data/Nat/Basic): Added a new lemma.

# breaks subrules 29.5 and 29.6 (past tense, missing `---` separator, non-checkbox dependency format)
This PR fixed issue #123 and depends on #5330.
```

## Mathlib4-Compliant
```text
# follows subrules 29.1, 29.2, 29.3, and 29.4
doc(CategoryTheory/EssentialImage): typo and punctuation

Fix a typo, add two periods.
```

```text
# follows subrules 29.1, 29.2, 29.4, 29.5, and 29.6
feat: the norm on `Unitization` is a C⋆-norm

Show that C⋆-algebras are always `RegularNormedAlgebra`s, so that their `Unitization` is equipped with a norm. Moreover, show this norm is a C⋆-norm.

Closes #123, #456

---
- [ ] depends on: #5330
- [ ] depends on: #5741
```