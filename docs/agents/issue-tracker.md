# Issue tracker: Hermes kanban board

Specs and tickets for this repo are cards on the Hermes kanban board on the `factory` box (default board). Do not create GitHub issues.

## Repo facts every ticket card needs

- `workspace_kind`: `worktree`
- `workspace_path`: `/home/factory/work/factory-test`
- `completion_contract`: `lhmont/factory-test`
- `branch`: `wt/<short-ticket-slug>`
- PR base branch: `dev`

## When a skill says "publish the spec to the issue tracker"

Create one card with `kanban_create`:
- title `Spec: <feature>`, body = the spec
- `assignee`: `orchestrator`, `triage`: true

The spec card is a record, not work: in triage it is never dispatched. Do not make it a parent of the tickets.

## When a skill says "publish the tickets"

Create one card per ticket with `kanban_create`, blockers first, so later tickets can name earlier card ids:
- `assignee`: `coder` (`designer` for design work)
- `parents`: the card ids of the tickets that block it; none if it can start now
- the repo facts above
- body sections: What to build, Seams to test, Acceptance, Blocked by, and a last line `Spec: <spec card id>`

A ticket card with an assignee is `ready-for-agent`; the board has no labels. A card with parents waits in `todo` until every parent is done.

## When a skill says "fetch the relevant ticket"

`kanban_show <card id>`.
