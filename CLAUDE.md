# Workflow

For every new feature or fix:

1. **Planning (plan mode, Opus):** Enter plan mode. Keep asking the user questions until every aspect of the architecture and design is worked through. Do not write code until the plan is agreed.
2. **Implementation (Sonnet):** Once the plan is agreed, the user switches the model to Sonnet. Work on a new git branch, never on `main`.
3. **TDD:** Write a failing test first, then the code to make it pass, then refactor.
4. **Ship:** Push the branch and open a PR for the feature. The user has authorized pushing and opening PRs as part of this workflow.
5. **Big features:** Split into stacked PRs, each branching off the previous one. Each PR should be small, reviewable on its own, and fit this project's layers (for example: backend API, then Judge0 integration, then frontend UI).

# Git

- Never add "Co-Authored-By: Claude" or any other Claude attribution line to commits or PR descriptions.
