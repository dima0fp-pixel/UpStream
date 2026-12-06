# RULE-15: LaTeX and Markdown Formatting in Docstrings

- **Category:** Documentation
- **Source of subrules:** https://leanprover-community.github.io/contribute/doc.html
- **Code Smell:** Lean declarations or variables referenced in plain text instead of backticks, or using unqualified declaration names when a clickable link in online docs is intended; writing raw URLs without enclosing them in angle brackets (`<...>`); or writing LaTeX in docstrings using unsupported delimiters (such as wrapping `\begin{*} ... \end{*}` environments in dollar signs)
# RULE-15: LaTeX and Markdown Formatting in Docstrings

- **Category:** Documentation
- **Source:** https://leanprover-community.github.io/contribute/doc.html
- **Code Smell:** References to Lean declarations or variables written in plain text instead of backticks, or unqualified declaration names used when a clickable link in online docs is intended; raw URLs written without enclosing angle brackets (`<...>`); or LaTeX in docstrings written with unsupported delimiters (such as wrapping `\begin{*} ... \end{*}` environments in dollar signs)
- **Subrules:**
  - **15.1:** We generally put references to Lean declarations or variables in between backticks. Writing the fully-qualified name (e.g. `finset.card_pos` instead of just `card_pos`) will turn the name into a link on our online docs.
  - **15.2:** Raw URLs should be enclosed in angle brackets `<...>` to ensure that they will be clickable online. (Some URLs, especially those with parentheses or other special symbols, may not be parsed correctly by the markdown renderer.)
  - **15.3:** When talking about mathematical symbols instead, it may be preferable to use LaTeX. LaTeX can be included in doc strings in three ways:
    - using single dollar signs `$...$` to render math inline,
    - using double dollar signs `$$...$$` to render math in "display mode", or
    - using environments `\begin{*} ... \end{*}` (without dollar signs).