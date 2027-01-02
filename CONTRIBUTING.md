# How we work at Adrus

Open the [Adrus Board](https://github.com/orgs/AdrusApp/projects/1/views/2) before starting work. Keep one issue per outcome, with one owner and a testable **Done when** sentence. Choose the main affected repository, add the issue to the [Backlog](https://github.com/orgs/AdrusApp/projects/1/views/3) and link every related PR there. Use private `adrus-docs` for internal work without a code repository.

## Keep the board current

| Status | What goes here |
| --- | --- |
| Backlog | Ideas and requests. Keep these out of the daily view. |
| Next | Up to three ready issues in priority order. Assign an owner before moving here. |
| Doing | One active issue per person. Help finish work in Verify before starting more. |
| Verify | Review, testing or a promised release is still pending. The owner follows through. |
| Done | The owner has checked the outcome, linked evidence and closed the issue. |

- Move the issue when work changes. If blocked, add `blocked`, write “Waiting for ___ from @___ before I can ___” and contact them today. Remove the label when resolved.
- Record decisions from chat on the issue. If work is dropped, close as **not planned** with a reason and archive it from the daily view.
- Use the existing weekly call for 15 minutes. Check Verify, resolve blockers and rank Next. When urgent work comes in, agree what it replaces.
- Forms categorize bugs and features. Board order sets priority. Agent labels are optional and do not determine team status.

## Pull requests and releases

- Branch from `main` using `feat/`, `fix/` or `chore/`. Keep PRs small, target `main` and use merge or rebase. No direct pushes or squash merges.
- Link the issue with `Refs #123` or `Refs AdrusApp/repo#123`. Use `Closes` only if merging completes the whole outcome. Otherwise the owner closes it after verification.
- Self-review and record the checks you ran. Get one teammate’s review for payments, authentication, permissions, database changes, shared APIs or deployments. Routine changes can be self-reviewed.
- For UI changes, update both Arabic and English translations and check Arabic RTL and English LTR.
- Backend and frontend deploy separately. In each affected repository, tag a selected main commit with `dev-*`, test it and tag that same commit with `prod-*`. See `adrus-frontend/docs/deployment.md`.
- Mobile pushes to main start release workflows. Confirm the intended build or distribution result before closing a release issue.

## Commits — Conventional Commits

```
<type>[(scope)][!]: <summary in the imperative>
```

`type` ∈ `feat` | `fix` | `chore` | `docs` | `refactor` | `test` | `perf` | `ci` | `build` | `revert`.

Use a short optional scope and add `!` for a breaking change. Examples include `fix(auth): handle expired sessions` and `feat(api)!: remove legacy endpoints`.

GitHub Actions checks new non-merge commits on pull requests and pushes to `main`. Check a branch locally with `python3 .github/scripts/commits.py check origin/main..HEAD`.

Each repository publishes a changelog from the history of `main`. Select the `changelog` branch in the relevant repository and open `CHANGELOG.md`. This keeps generated commits out of deployments. To refresh after a skipped CI run, run **Conventional Commits** manually on `main`. Versions and release tags stay manual.

## Secrets

Never commit `.env*` files. Secrets live in GitHub **Actions secrets** (CI) or on the server. If a secret ever lands in a commit: **rotate it first**, then clean up history.
