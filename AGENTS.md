# factory-test

Toy repo for testing the Hermes software factory. Run the tests: `python3 -m unittest -v`.

## Branches

- `dev` is the default branch. Every PR targets `dev`.
- `main` is production. Only the owner changes it, with a release PR from `dev`.

## Agent skills

### Issue tracker

Work is tracked as cards on the Hermes kanban board on the `factory` box, not in GitHub Issues. See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
