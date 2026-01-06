# Repository Guidelines

## Project Structure & Module Organization

This repository is currently empty; there is no established source tree yet. When adding code, prefer a simple, discoverable layout and keep top-level folders few and well-named. Example baseline structure to follow once code is introduced:

- `src/` for application or library source
- `tests/` for automated tests
- `scripts/` for developer utilities
- `assets/` for static files (images, fixtures, etc.)

If a different structure is chosen, document it here and keep related files together (e.g., colocate tests alongside modules if that becomes the project norm).

## Build, Test, and Development Commands

No build or test commands are defined yet. Once tooling is added, list the exact commands here with short descriptions. Example format:

- `npm run dev` — start the local dev server
- `npm test` — run the test suite
- `make build` — produce a release build

## Coding Style & Naming Conventions

No language-specific style guide is defined yet. When code is introduced, prefer:

- Consistent indentation (declare the standard, e.g., 2 or 4 spaces)
- Clear, descriptive names (e.g., `user_profile.ts`, `UserProfileService`)
- Automated formatting/linting if applicable (add the tool and command here)

## Testing Guidelines

There is no testing framework configured yet. When tests are added, specify:

- Framework and runner (e.g., pytest, Jest)
- Naming pattern (e.g., `test_*.py` or `*.spec.ts`)
- How to run targeted tests and the full suite

## Commit & Pull Request Guidelines

No commit history exists, so there is no established convention. Until one is defined, use clear, imperative subjects and include a short body when context is needed (e.g., “Add initial CLI skeleton”). For pull requests:

- Provide a concise summary of changes
- Link related issues if they exist
- Include screenshots or logs for user-facing changes

## Agent-Specific Notes

If you add automation or agent workflows, document any required scripts, environment variables, or setup steps here so contributors can reproduce them quickly.
