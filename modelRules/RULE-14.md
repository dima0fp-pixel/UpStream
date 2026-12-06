# RULE-14: Documentation Linting Conventions

- **Category:** Documentation
- **Source of subrules:** https://leanprover-community.github.io/contribute/doc.html
- **Code Smell:** Definitions, theorems/lemmas, or tactics missing docstrings that fail the `docBlame`, `docBlameThm`, or `tacticDocs` linters; or failure to invoke `#lint` with the appropriate linter flags at the end of a file to verify documentation coverage
- **Subrules:**
  - **14.1:** The `docBlame` linter lists all definitions that do not have doc strings. The `docBlameThm` linter will lists theorems and lemmas that do not have doc strings. The `tacticDocs` linter lists all tactics that do not have docstrings.
  - **14.2:** To run only the `docBlame` linter, add the following to the end of your lean file: `#lint only docBlame`
  - **14.3:** To run only the `docBlame` and `docBlameThm` linters, add the following to the end of your lean file: `#lint only docBlame docBlameThm`
  - **14.4:** To run the all default linters, including `docBlame` and `tacticDocs`, add the following to the end of your lean file: `#lint`
  - **14.5:** To run the all default linters, including `docBlame` and run `docBlameThm`, add the following to the end of your lean file: `#lint docBlameThm`