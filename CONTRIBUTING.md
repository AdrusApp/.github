# Contributing — how we work

These conventions apply to **every AdrusApp repo**. They exist so three people can ship five apps without stepping on each other.

## The one rule

**If it isn't an issue on the Adrus Board, it isn't happening.** All work — code, infra, marketing — enters as an issue and gets triaged in the weekly planning call.

## Branches & PRs (GitHub Flow)

- `main` is the only long-lived integration branch. Start short-lived branches from `main` and target `main` in pull requests. There is no separate `develop` branch in maintained repositories.
- Keep `main` deployable. **No direct pushes** — every change is a PR.
- Branch names: `feat/<slug>`, `fix/<slug>`, `chore/<slug>`.
- Keep PRs small and focused; open a **draft PR** early for work in progress.
- Use **Create a merge commit** or **Rebase and merge**. Squash merging is disabled.
- For `adrus-backend` and `adrus-frontend`, merges do not deploy. In each repository, push a `dev-*` tag on the selected `main` commit. After verification, push a `prod-*` tag on that same commit. See `adrus-frontend/docs/deployment.md`.
- Request review from the most relevant teammate when useful. No approvals are required.
- Link the issue in the description (`Closes #123`) so the board updates itself.

## Commits — Conventional Commits

```
<type>[(scope)][!]: <summary in the imperative>
```

`type` ∈ `feat` | `fix` | `chore` | `docs` | `refactor` | `test` | `perf` | `ci` | `build` | `revert`.

Use a short optional scope and add `!` for a breaking change. Examples include `fix(auth): handle expired sessions` and `feat(api)!: remove legacy endpoints`.

GitHub Actions checks new non-merge commits on pull requests and pushes to `main`. Check a branch locally with `python3 .github/scripts/commits.py check origin/main..HEAD`.

Each repository publishes a changelog from the history of `main`. Select the `changelog` branch in the relevant repository and open `CHANGELOG.md`. This keeps generated commits out of deployments. To refresh after a skipped CI run, run **Conventional Commits** manually on `main`. Versions and release tags stay manual.

## Bilingual rule (ar / en)

Every user-facing string exists in **both** `ar.json` and `en.json`. Arabic is the default locale and renders **RTL** — test both directions for any UI change.

## Labels

`type:*` (bug / feature / chore) · `priority:P0..P2` · `area:*` (backend / web / dashboard / mobile / desktop / infra / marketing) · `blocked` · `launch-v1`.

The canonical set lives in this repo — sync it to a repo with:

```bash
gh label clone AdrusApp/.github --repo AdrusApp/<repo> --force
```

## Secrets

Never commit `.env*` files. Secrets live in GitHub **Actions secrets** (CI) or on the server. If a secret ever lands in a commit: **rotate it first**, then clean up history.
