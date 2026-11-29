# Blockers, Conflicts & Retrospective

## 1. Blocking Points & Technical Hurdles
*(Log real issues encountered during development and how they were resolved.)*

| Date | Blocker / Conflict | Impact | Resolution |
| :--- | :--- | :--- | :--- |
| 2026-11-29 | `MazeGenerator` draws a closed `42` block in the center and uses bitmask walls | Blocked naive center spawning and tile-based wall checks | Designed `MazeAdapter` with bitmask decoding (`can_move`) and BFS-based `get_safe_center()` |
| `YYYY-MM-DD` | *(Add new blockers as they arise)* | — | — |

## 2. Project Retrospective *(Fill before defense)*
- **What went well:** *(e.g., modular architecture, smooth Git workflow)*
- **What could be improved:** *(e.g., earlier packaging tests, tighter time estimates)*
- **Key lessons learned:** *(e.g., adapting to external packages, working under MLX constraints)*