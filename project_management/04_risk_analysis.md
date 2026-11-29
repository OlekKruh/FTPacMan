# Risk Analysis & Mitigation Plan

## 1. Risk Matrix

| ID | Risk | Category | Likelihood | Impact | Mitigation (Prevention) | Contingency (Fallback) |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| **R1** | `MazeGenerator` hits `RecursionError` on large maps modified during defense | Technical | Medium | High | Clamp `width` and `height` in `ManConfig` to safe upper bounds; wrap generator calls in `try/except`. | Catch the exception in `MazeAdapter`, log a clear warning, and regenerate with safe default dimensions. |
| **R2** | Spider spawns inside the closed `42` block (bitmask `15`) in the center | Technical | High | High | Implement `get_safe_center()` in `MazeAdapter` using BFS from the grid center to locate the nearest open cell. | Fallback to the first valid non-corner corridor tile if center search fails. |
| **R3** | Accidental use of `Pygame` features without MLX equivalents (e.g., `mixer`, `sprite`, `transform`) | Compliance | Medium | Critical | Isolate all `Pygame` calls strictly inside `src/gfx/` and `ManInput`; verify every function against MLX docs during PR reviews. | Refactor non-compliant calls into pure Python logic or pre-sized static assets before defense. |
| **R4** | Corrupted or malicious `config.json` / `highscores.json` causes a traceback | Compliance | High | Critical | Centralize file I/O in `ManIO` using `with` blocks; validate types, strip `#` comments, ignore unknown keys, and clamp values. | Fallback to hardcoded safe defaults (or an empty leaderboard) with a clean console message; use `exits.py` only for fatal CLI/syntax errors. |
| **R5** | Unfair difficulty or broken movement due to level speed scaling | Gameplay | Medium | Medium | Keep base ICE speed below Spider speed (`0.7` vs `1.0`) and cap maximum speed so entities cannot skip walls. | Tune scaling constants in `ManConfig` during acceptance testing. |
| **R6** | Packaging issues or missing assets in the standalone Itch.io build | Delivery | Medium | High | Keep relative asset paths consistent; start testing packaging scripts (e.g., PyInstaller) at least 3 days before deadline. | Test the built binary in a clean directory/environment outside the repo and bundle minimal run instructions. |
| **R7** | Merge conflicts or uneven workload between teammates | Team | Low | Medium | Enforce clear module ownership (`02_team_organization.md`), feature branches, and 2-day sync-ups. | Resolve blockers jointly during syncs and rebalance backlog items on the GitHub Kanban board. |

## 2. Review Cadence
- Risks are reviewed during each 2-day team sync.
- New technical blockers discovered during implementation are logged here and tracked in `06_blockers_and_retrospective.md`.