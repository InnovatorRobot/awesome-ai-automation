# Contributing

Thanks for helping improve this reference!

## Ways to contribute

- **Fix an example** — if something is broken or outdated, open a PR with the fix.
- **Suggest a tool** — open an issue with the *Suggest a tool* template.
- **Report a problem** — open an issue with the *Bug report* template.

## Adding an entry

1. Put it in the right section: `<section>/<tool-name>/`.
2. Start from [`.github/ENTRY_TEMPLATE.md`](.github/ENTRY_TEMPLATE.md) for the entry's `README.md`.
3. Add one row for it to the section's `README.md` index.

## Rules for examples

1. One idea per example — small, focused and readable.
2. List requirements (language version, packages, API keys) at the top of the README.
3. Pin dependencies (`requirements.txt`, `package.json`).
4. Read secrets from environment variables. Never commit keys, tokens or `.env` files.
5. Link the primary source (official docs, repo or announcement).
6. Don't invent APIs — follow the official docs.
