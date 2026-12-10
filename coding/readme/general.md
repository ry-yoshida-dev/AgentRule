# General README Rules

## Content

- Keep a `README.md` concise and start it with an `Overview`.
- Add an `Examples` section where it helps the reader.
- Put detailed reference material, such as APIs, file formats, and protocols, in a separate document and link it from the `README.md`.
- When drawing a diagram, follow [diagram.md](diagram.md).

### Root README

- Include an `Overview` of what the project does in a few sentences, `Installation`, and `Usage` with minimal examples. Add `Development` only for steps that differ from the conventions of the project's tools.
- When the `README.md` lists what the project supports, such as models, methods, or platforms, put a table in the `Overview` if every item can be compared by the same attributes (e.g., each model's presets). If the table grows beyond about 10 rows, make each row a category that maps to a sub-directory (e.g., supervised and unsupervised), link the row to that sub-directory's `README.md`, and let its `Components` table list the items.

### Sub-directory README

- Include a `Components` table linking each file or sub-directory (except package initializers such as `__init__.py`) to its responsibility.
- Include only the `Overview`, the `Components` table, and optionally `Examples`. Do not describe implementation details.

## Maintenance

- When a code change affects public behavior, architecture, or usage, update the corresponding `README.md`.
- When adding to a `README.md` for a new feature, check that the addition is not redundant. If it makes the text too long, restructure the `README.md` and edit it down to what the reader needs.
