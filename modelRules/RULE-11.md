# RULE-11: Tactics, Elaborators, and Meta Interface Naming Conventions

- **Category:** Naming
- **Source of subrules:** https://leanprover-community.github.io/contribute/naming.html
- **Code Smell:** Surface syntax tokens for tactics, attributes, commands, or non-notation term elaborators written in `camelCase` or `UpperCamelCase` instead of `lower_snake_case` (`"normNum"`, `"toAdditive"`, `"#deprecatedModule"`, `"fastInstance%"`); a permanent command prefixed with `#` (other than `#adaptation_note`) or a temporary/test command missing `#`; or a meta-code declaration name that violates standard Lean declaration naming conventions
- **Subrules:**
  - **11.1:** Tactics should use `lower_snake_case`, e.g. `norm_num`.
  - **11.2:** Attributes should use `lower_snake_case`, e.g. `@[to_additive]`.
  - **11.3:** Commands should use `lower_snake_case`, e.g. `deprecated_module`, and the first token should be prefixed by `#` if and only if it is a temporary or test command (i.e. not to be committed to mathlib) such as `#check`. (`#adaptation_note` is an exception to this, as a "long-term temporary command".)
  - **11.4:** Non-notation term elaborators should use `lower_snake_case`, and may often be followed by `%`, e.g. `fast_instance%`. (This convention does not necessarily apply to elaborators which attempt to "mimic" other declarations or functions while providing additional elaboration-time functionality, such as `MDiffAt[_]`.)
  - **11.5:** All syntax is allowed to use multiple tokens separated by whitespace (e.g. `#whats_new in ...`); the conventions above only refer to casing within each token. Declaration names in meta code should follow the typical naming conventions.

## Non-Compliant
```lean
syntax (name := normNum) "normNum" : tactic -- breaks subrule 11.1 (tactics must use `lower_snake_case`)
syntax (name := toAdditive) "toAdditive" : attr -- breaks subrule 11.2 (attributes must use `lower_snake_case`)
syntax (name := deprecatedModule) "#deprecatedModule" : command -- breaks subrule 11.3 (permanent commands omit `#` and use `lower_snake_case`)
syntax (name := checkTactic) "check_tactic" : command -- breaks subrule 11.3 (temporary/test commands must be prefixed with `#`)
syntax (name := fastInstance) "fastInstance%" : term -- breaks subrule 11.4 (non-notation term elaborators must use `lower_snake_case`)
```

## Mathlib4-Compliant
```lean
syntax (name := normNum) "norm_num" : tactic -- follows subrules 11.1 and 11.5 (surface token is `lower_snake_case`; meta declaration name follows standard Lean conventions)
syntax (name := toAdditive) "to_additive" : attr -- follows subrules 11.2 and 11.5
syntax (name := deprecatedModule) "deprecated_module" : command -- follows subrules 11.3 and 11.5
syntax (name := checkTactic) "#check_tactic" : command -- follows subrules 11.3 and 11.5
syntax (name := fastInstance) "fast_instance%" : term -- follows subrules 11.4 and 11.5
```