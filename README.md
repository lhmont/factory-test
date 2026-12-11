# factory-test

Toy repo for testing the Hermes software factory.

- `dev`: default branch. Agents open PRs here; the reviewer merges. Each merge "deploys" to the `dev` environment.
- `main`: production. Changes come only by a release PR from `dev`. Each merge waits in the `production` environment for the owner's approval.

Run the tests: `python3 -m unittest -v`
