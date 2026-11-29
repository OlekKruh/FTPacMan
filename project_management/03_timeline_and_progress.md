# Project Timeline & Progress Tracking

> [!WARNING]
> **Work in Progress (WIP):** Planned dates are tentative until final sync. Actual dates are updated continuously during development.

## 1. Project Roadmap (Gantt Chart)

```mermaid
gantt
    title Cyber Pac-Man Development Roadmap
    dateFormat  YYYY-MM-DD
    axisFormat  %b %d

    section Phase 1: Foundation
    Repo setup, Makefile & PM docs       :active, p1_1, 2026-11-29, 7d
    Config loader & ManIO                :p1_2, after p1_1, 7d
    MazeAdapter (A-Maze-ing integration) :p1_3, after p1_1, 7d

    section Phase 2: Core Gameplay
    Entities & State Machine (ManApp)    :p2_1, after p1_2, 7d
    Movement, bitmask walls & collisions :p2_2, after p1_3, 7d
    ICE Agent AI & timers                :p2_3, after p2_2, 7d

    section Phase 3: Graphics & UI
    GfxScreen, GfxSubnet & HUD           :p3_1, after p1_3, 7d
    Menus, Highscores & Input            :p3_2, after p3_1, 7d
    Entity rendering & sprites           :p3_3, after p2_1, 7d

    section Phase 4: Polish & Delivery
    Backdoor (Cheat Mode)                :p4_1, after p2_3, 7d
    Unit tests, lint & Acceptance Tests  :p4_2, after p3_3, 7d
    Packaging & Itch.io deployment       :p4_3, after p4_2, 7d