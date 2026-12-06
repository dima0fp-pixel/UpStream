# RULE-18: Module Headers, Copyright, Imports, and Docstring Spacing

- **Category:** Style
- **Source of subrules:** https://leanprover-community.github.io/contribute/style.html
- **Code Smell:** `Author:` used instead of `Authors:` for a single author, a period at the end of the `Authors:`, or use of `and` instead of commas between author names; omitted `module` keyword on its own line immediately after the copyright header; failure to separate `public import`, `import`, and `import all` groups with blank lines, a blank line between `meta` and non-`meta` imports within a group, leaving imports unsorted alphabetically, or `meta`-importing tactics into theory files; or misplaced blank lines around or inside the `/-! ... -/` module docstring
- **Subrules:**
  - **18.1:** Module headers — The file header should contain copyright information, a list of all the authors who have made significant contributions to the file, the imports, and a description of the file's contents. All files should be modules.
  - **18.2:** Copyright header — Regarding the list of authors: use `Authors` even when there is only a single author. Don't end the line with a period, and use commas (`, `) to separate all author names (so don't use `and` between the penultimate and final author.)
  - **18.3:** Imports (`module` and grouping) — Put the `module` keyword on its own line right after the copyright header. Skip a line, then group all `public` imports together; skip another line, then group all imports together. (If any `import all`s are present, skip another line and group them together.)
  - **18.4:** `meta` imports and alphabetical order — Put any `meta` imports at the top of each group formed in this way, without skipping a line between `meta` and non-`meta` imports. (Note: usually, `meta` imports will only appear in files defining tactics or notation. Tactics themselves should generally not be `meta`-imported into theory files; ordinary imports suffice.) Keep the imports alphabetical within each (sub)block.
  - **18.5:** Minimizing imports — Try to minimize imports: the `#min_imports` command (you can run this anywhere in the file) can help you with this. We also try to avoid redundant transitive imports; the `#norm_imports` command can you help with this.
  - **18.6:** Module docstrings — After the copyright header and the imports, skip (exactly) one line and please add a module docstring (delimited with `/-!` and `-/`, which should each be on their own line, but with no further blank lines surrounding the enclosed text) containing:
    - a title of the file
    - a summary of the contents (the main definitions and theorems, proof techniques, etc…)
    - notation that has been used in the file (if any)
    - references to the literature (if any)
    Skip (only) one line after the module docstring. New bibliography entries should be added to `docs/references.bib`.