# Team Organization & Workflow

> **⚠️ WIP:** Draft version. Finalized after team sync.

## 1. Roles & Responsibilities
| Member | Primary Ownership | Secondary / Shared |
| :--- | :--- | :--- |
| **okruhlia** | `TODO`| Code reviews, architecture, testing |
| **kslimak** | `TODO`| Code reviews, assets, documentation |

## 2. Git & Code Quality Rules
- **Branching:** `main` is protected and always playable; new features and fixes are developed in dedicated branches (e.g., `feat/<module>`, `fix/<issue>`).
- **Pull Requests:** Every merge into `main` requires a PR and at least one peer review from the teammate.
- **Pre-merge Checks:** Code must pass `make lint` (`flake8` + `mypy`) and basic manual testing before merging.

## 3. Communication & Decision Making
- **Sync-ups:** Scheduled check-ins every 2 days to review progress, identify blockers, and provide peer assistance or consultations. Meetings take place either in person on campus or online via Google Meet.
- **Architecture & Conflicts:** Design disagreements and technical blockers are resolved collaboratively through open discussions or quick brainstorming sessions, with strict priority given to code simplicity and subject requirements.

## 4. Task & Issue Tracking
- **Kanban Board:** Managed via GitHub Projects.
- **Columns:** `Backlog` → `In Progress` → `In Review` → `Done`.
- **Issue Handling:** Bugs and blockers are logged as GitHub Issues with priority labels and assigned to the module owner.