# RULE-13: Declaration and Tactic Docstring Conventions

- **Category:** Documentation
- **Source of subrules:** https://leanprover-community.github.io/contribute/doc.html
- **Code Smell:** Definitions or major theorems missing docstrings; docstrings using plain comments (`--` or `/-`) instead of `/-- ... -/`; indenting subsequent lines of a docstring; omitting a trailing period on a complete-sentence docstring; failure to bold named theorems (`**mean value theorem**`); description of low-level implementation details instead of mathematical meaning; or tactic docstrings that do not start with a complete sentence having the tactic as subject, omitted bulleted list of options/forms, or failure to format `Examples:` as a sequence of code blocks
- **Subrules:**
  - **13.1:** Every definition and major theorem is required to have a doc string. (Doc strings on lemmas are also encouraged, particularly if the lemma has any mathematical content or might be useful in another file.)
  - **13.2:** Doc strings are introduced using `/--` and closed by `-/` above the definition, with either newlines or single spaces between the markers and the text. Subsequent lines in a doc string should not be indented. They can contain Markdown and LaTeX.
  - **13.3:** If a doc string is a complete sentence, it should end in a period. Named theorems, such as the **mean value theorem**, should be bold-faced (with two asterisks before and after).
  - **13.4:** Doc strings should convey the mathematical meaning of the definition. They are allowed to lie slightly about the actual implementation.
  - **13.5:** Tactics should have a docstring that is complete and self-contained but brief. It should start with a full sentence that has the tactic as the subject (e.g. `"rewrite [e] uses the expression e as a rewrite rule on the main goal."`). All different options and forms of the tactic should appear in a bulleted list, and the `Examples:` section, if any, should be a sequence of code blocks.
  