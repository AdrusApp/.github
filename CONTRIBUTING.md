# How we work at Adrus

Start with the [Daily board](https://github.com/orgs/AdrusApp/projects/1/views/2). **Demo the result to the team before closing an issue as completed or moving it to Done.**

## The board

| Status | What to do |
| --- | --- |
| [Backlog](https://github.com/orgs/AdrusApp/projects/1/views/3) | Anyone can add an idea. Open one issue per goal. Say what needs to change and how you’ll know it works. |
| Next | Keep Next as short as possible. Agree as a team, rank by priority and give each issue one owner. |
| Doing | Check Verify first. Work on one issue at a time per person. |
| Verify | Check the result and demo it to the team. Keep the issue here until the demo. |
| Done | After the demo, close the issue if it meets **Done when**. Otherwise, move it back to Doing. |

- Keep decisions and related PRs on the issue. Use private `adrus-docs` for internal work without a code repo.
- Stuck? Add `blocked`, say what you need and ask for help immediately. Remove the label once unblocked.
- Dropped the work? Close as **not planned** and archive it.
- Use 20 minutes each week. Spend 10 on demos, 5 on blockers and decisions, and 5 agreeing on Next. Skip status reports.

Use `bug`, `enhancement` and `blocked` for everyday work. Board order sets priority. Each area has a primary contact and a backup listed in the private docs README. Anyone can contribute.

## Pull requests

- Branch from `main` with `feat/`, `fix/` or `chore/`. Open a small PR to `main`. Merge or rebase. No direct pushes or squash merges.
- Link the issue with `Refs #123` or `Refs AdrusApp/repo#123`. Avoid automatic closing keywords so the issue stays open for the demo.
- Review your changes and say how you tested them. Ask one teammate to review changes to payments, login, permissions, databases, shared APIs or deployments.
- For UI changes, check Arabic (RTL) and English (LTR). Update both translations when text changes.

## Commits and releases

- Use Conventional Commits like `fix(auth): handle expired sessions`. Add `!` for breaking changes. GitHub checks commit messages and publishes `CHANGELOG.md` on the `changelog` branch.
- Release the backend and frontend separately. Tag a commit on `main` with `dev-*`, test it, then tag the same commit with `prod-*`. See `adrus-frontend/docs/deployment.md`.
- Mobile releases start on pushes to `main`. Check the build and where it went.

Keep secrets in GitHub Actions secrets or on the server. Never commit `.env*` files. If a secret leaks, rotate it first, then clean up history.
