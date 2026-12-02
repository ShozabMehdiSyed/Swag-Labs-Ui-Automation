# GitHub Guide

## Branches
- `main` is protected: nobody pushes directly, only merges through a Pull Request.
- Work on short branches: `feature/login-tests`, `feature/redis-data`, `fix/cart-locator`.

## Daily flow
1. Create an **Issue** for the task and assign it to a member.
2. `git checkout -b feature/<name>`
3. Commit small and often: `git commit -m "Add CartPage"`
4. Push and open a **Pull Request** (use the template, write `Closes #<issue>`).
5. CI runs lint + tests (chromium, firefox) + builds the Allure report.
6. The other member reviews and approves; then **Merge**.
7. Merge to `main` triggers CI again and publishes the Allure report to GitHub Pages.

## One-time repository settings
- Settings -> Branches -> add rule for `main`: require a PR, require 1 approval, require the `lint` and `test` checks.
- Settings -> Pages -> Source: **GitHub Actions**.
- Projects -> new board (To do / In progress / Done) linked to the Issues.

## Suggested task split (2 people)
| Member A | Member B |
|---|---|
| `pages/` (POM) + step definitions | `data_sources/` + `scripts/seed_data.py` |
| `features/` scenarios | CI workflow + Allure + GitHub settings |
| README: setup & usage | README: architecture & GitHub guide |
