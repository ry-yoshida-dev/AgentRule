---
paths:
  - "**/pyproject.toml"
---

# pyproject.toml Rules

## Dependencies

- Manage dependencies with uv, and set a 7-day cooldown:

  ```toml
  [tool.uv]
  exclude-newer = "7 days"
  ```

- When a newer release is required, such as for a security fix, exempt only that package with `exclude-newer-package`.
- Declare dependencies with lower bounds (`>=`), not exact pins (`==`). Exact versions belong in the lockfile.
- Use `==` only for sibling packages released in lockstep with this one. Within one repository, reference them as workspace members or path sources instead.

## Ruff

- Configure Ruff to enforce the rules in [python.md](../language/python.md) that it can check:

  ```toml
  [tool.ruff.lint]
  select = ["E", "F", "I", "UP", "D", "ANN", "ISC001", "ISC002", "PGH003"]

  [tool.ruff.lint.pydocstyle]
  convention = "numpy"

  [tool.ruff.lint.per-file-ignores]
  "tests/**" = ["D100", "D101", "D102", "D103", "D104"]
  ```

- Do not enable `ISC003`. It requires implicit string concatenation, which python.md prohibits.
- Format code with `ruff format`.
