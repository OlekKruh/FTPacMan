# Project Analysis & Technical Choices

## 1. Project Overview & Goals
- **Goal:** We are building classic Pac-Man mechanics as a hands-on exercise to sharpen our software engineering and OOP skills, wrapped in a gritty cyberpunk aesthetic (who knows - maybe CD Projekt Red will spot this and add it as a breach minigame in their next title =)). We chose this setting because navigating a maze, collecting items, and evading pursuers naturally mirrors a netrunner infiltrating a corporate subnet - plus, building a straight clone without a fresh creative twist would be way too boring.
- **Key Deliverables:** 
  - A complete, playable game featuring **10 escalating subnet levels** (security layers).
  - A **dynamic subnet generator** powered by the provided `A-Maze-ing` package and external JSON configuration files.
  - A **robust configuration loader** with schema validation and error handling.
  - A **persistent highscore tracker** (breach log) and a sleek cyberpunk **GUI**.
  - A dedicated **"Backdoor" cheat mode** for testing, debugging, and bypassing security layers.
  - A **standalone packaged build** ready for distribution (e.g., on Itch.io).
  - Comprehensive **project documentation** covering architecture, setup, and gameplay.

## 2. Core Constraints (from Subject)
- Python 3.10+, strict `flake8` & `mypy` compliance, PEP 257 docstrings, zero unhandled tracebacks.
- Graphics library usage restricted strictly to functions with direct MLX equivalents.
- External `A-Maze-ing` package used as-is (`perfect=False`) without modifying its source code.
- Resilient config parsing (JSON with `#` comments, clamping invalid values to safe defaults).

## 3. Technical Decisions & Rationale

| Area | Decision | Alternatives Considered | Why We Chose This |
| :--- | :--- | :--- | :--- |
| **Graphics** | Pygame (MLX-equivalent subset only) | Raw MLX, Tkinter | Simplifies cross-platform support, layer rendering, and input handling while strictly adhering to MLX constraints. |
| **Maze Integration** | Adapter pattern (`MazeAdapter`) | Direct calls to `MazeGenerator` everywhere | Decouples external interface details, bitmask wall decoding, and routing around the central `42` block. |
| **Architecture** | Modular (`Entities` / `Managers` / `GFX` / `Utils`) | Monolithic game loop | Enables clean task delegation across the team, simplifies unit testing, and speeds up fixes during peer evaluations (Recode). |
| **Highscores** | Local JSON file | SQLite, plain TXT/CSV | Human-readable, requires zero external dependencies, and is easy to validate against corrupted data. |
| **Environment** | `uv` + `Makefile` | `pip` + `venv`, `poetry` | Provides ultra-fast dependency resolution and a reproducible environment via the lockfile. |
| **Visual Style** | Cyberpunk corporate-hacking theme | Classic Pac-Man clone | Makes the project visually distinct, with consistent lore terminology documented in the README legend. |

## 4. Intentional Trade-offs & Exclusions
- **No Audio (`pygame.mixer`):** Excluded to strictly respect the MLX-equivalence rule.
- **No `pygame.sprite` / `colliderect`:** All movement and collision logic is written in pure Python for the same reason.
- **Dynamic Window Scaling (2/3 of screen):** Chosen so the game fits both laptops and large monitors cleanly.
- **No Runtime Sprite Scaling or Rotation (`pygame.transform` excluded):** To strictly maintain parity with MiniLibX capabilities.