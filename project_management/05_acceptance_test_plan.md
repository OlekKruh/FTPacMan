# Acceptance Test Plan & Defect Log

> [!NOTE]
> Execute all test cases before merging the final release and packaging the build. Mark status as `Pass`, `Fail`, or `Pending`.

## 1. Acceptance Test Cases

| ID | Area | Test Scenario | Expected Result | Status |
| :--- | :--- | :--- | :--- | :---: |
| **AT-01** | CLI & Config | Launch `python3 pac-man.py config.json` with valid config containing `#` comments | Game starts cleanly; comment lines are ignored | Pending |
| **AT-02** | Faulty Config | Pass negative `lives`, missing keys, unknown keys, or oversized dimensions | Unknown keys ignored; bad values clamped to defaults with console warning; **no traceback** | Pending |
| **AT-03** | Fatal Errors | Launch with missing file, wrong arg count, or broken JSON syntax | Clean error message to `stderr` via `exits.py`; clean exit; **no traceback** | Pending |
| **AT-04** | Maze Gen | Start Level 1 twice, then advance to Level 2 | Level 1 layout is identical (fixed seed); Level 2+ are random; Spider never spawns inside `42` block | Pending |
| **AT-05** | Core Loop | Move Spider (WASD/Arrows), collect all Data Packets, eat Exploit Node & vulnerable ICE | Walls block movement; ICE flee when vulnerable and respawn in corners after delay; level clears when all packets eaten | Pending |
| **AT-06** | Progression | Complete levels, hit timer limit, lose all lives, pause/resume | Score & lives persist across levels (10+ levels); pause freezes timer and entities; 0 lives triggers Game Over | Pending |
| **AT-07** | Backdoor | Press `F1` (Invincibility), `F2` (Skip), `F3` (Freeze), `F4` (+1 Life), `F5` (Speed) | Each cheat toggles/triggers cleanly without conflicting with WASD movement | Pending |
| **AT-08** | Highscores | Win/Lose, enter valid & invalid names (>10 chars, symbols), delete/corrupt JSON file | Only ≤10 alphanumeric/space chars accepted; Top 10 persists across restarts; corrupt file recovers safely | Pending |
| **AT-09** | UI & HUD | Navigate Main Menu, Highscores, Instructions, Pause, Victory, Game Over | All screens accessible; HUD always displays score, lives, level, and remaining time | Pending |
| **AT-10** | Quality & Build | Run `make install`, `make lint`, `make clean`, and test packaged Itch.io build | Zero `flake8`/`mypy` errors; standalone build runs outside the repo with included instructions | Pending |

## 2. Defect Log (Bugs Found & Fixed)

| Bug ID | Related Test | Description | Fix / Resolution | Fixed By | Status |
| :--- | :---: | :--- | :--- | :---: | :---: |
| **BUG-01** | — | *(Log bugs discovered during testing here)* | — | — | — |