# RULE-17: Line Length and Declaration Length Conventions

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** Code lines exceeding 100 characters; monolithic proofs, definitions, or commands exceeding the 200 non-comment line linter limit (or proofs longer than ~30 lines that should be factored out); a long proof split at arbitrary points instead of natural, self-contained intermediate statements; or an unsplittable long proof left without inline comments explaining the argument
- **Subrules:**
  - **17.1:** Line length — Lines should not be longer than 100 characters.
  - **17.2:** Declaration length — Proofs, definitions, and other commands should be kept short: splitting one long proof into several shorter ones improves compilation time and often also makes it easier to re-use code elsewhere.
  - **17.3:** Rather than splitting proofs arbitrarily, try to find natural splitting points, so that the individual steps are reasonably self-contained statements.
  - **17.4:** A hard limit of 200 non-comment lines is enforced by a linter, but the ideal length is considerably shorter still, and PR reviewers will probably raise questions about any proofs of more than 30 lines or so.
  - **17.5:** Comments do not count towards line-length limits, and if you have a long proof that can't be usefully split up, please add some inline comments to explain the argument.