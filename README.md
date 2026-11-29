*This project has been created as part of the 42 curriculum by okruhlia, kslimak.*

# Pac-Man: Ghosts! More ghosts! (Cyber-Breach Edition)

## 1. Description
For educational purposes, this project recreates the core mechanics of the classic 1980 arcade game Pac-Man reimagined in a cyberpunk corporate-hacking setting. You play as a **Spider** (netrunner) infiltrating layered corporate **Subnets**, extracting **Data Packets** while evading autonomous **ICE Agents** and leveraging corner **Exploit Nodes** to turn the tables.

Built in Python (3.10+), the project follows object-oriented programming (OOP) principles and a modular architecture featuring autonomous enemy AI, dynamic level generation via an external maze package, a persistent highscore system, and a complete graphical interface.

### Terminology Legend (Cyberpunk ↔ Classic Pac-Man)
To keep the codebase, configuration, and documentation easy to navigate, here is how our theme maps to classic Pac-Man concepts:

| Cyberpunk Term | Classic Pac-Man Equivalent | Description |
| :--- | :--- | :--- |
| **Spider (Netrunner)** | Pac-Man (Player) | Controlled character navigating the network |
| **ICE Agent** | Ghost | Autonomous security program patrolling the subnet |
| **Subnet** | Maze / Level | Generated corridor grid of a corporate server |
| **Data Packet** | Pacgum (Dot) | Standard collectible required to clear the level |
| **Exploit Node** | Super-pacgum (Power Pellet) | Corner node that makes ICE agents vulnerable |
| **Backdoor** | Cheat Mode | Developer tools for peer-review testing |
| **Breach Record** | Highscore | Saved Top-10 leaderboard entry |

## 2. Instructions

### Installation
To install the project dependencies (including the assigned `A-Maze-ing` package) in an isolated environment, run:
```
make install
```

### Execution
You can launch the game via `Makefile` or directly from the command line by passing a JSON configuration file as the single required argument:
```
make run
# or
python3 pac-man.py config.json
```

### Development Commands
- `make debug`: Runs the game in debug mode (using `pdb`).
- `make lint`: Runs `flake8` and `mypy` to verify coding standards and static typing.
- `make clean`: Removes cache files (e.g., `__pycache__`, `.mypy_cache`).

## 3. Configuration
The game is configured via a JSON file (e.g., `config.json`) passed as a CLI argument. The loader strips comment lines starting with `#` prior to parsing. Unknown keys are ignored, and any missing or out-of-range values are clamped to safe defaults with a clear warning message instead of crashing.

**Default Keys & Values:**
- `highscore_filename`: `"highscores.json"` (Path to the persistent leaderboard file)
- `levels`: Array of at least 10 level objects, each defining:
  - `width`, `height`: Grid dimensions (clamped to safe bounds)
  - `data_packets`: Target number of Data Packets (clamped to available corridor tiles)
  - `level_max_time`: Time limit in seconds (default `90`)
  - `seed`: Fixed seed for Level 1 (`42`); omitted/random for subsequent levels
- `lives`: `3` (Starting lives)
- `spider_base_speed`: `1.0` (Base player movement speed)
- `points_per_data_packet`: `10`
- `points_per_exploit_node`: `50`
- `points_per_ice_agent`: `200`
- `ice_agent_base_speed`: `0.8` (Base enemy speed, scales with level)
- `ice_agent_base_vulnerability_duration`: `10.0` (Seconds ICE agents remain vulnerable)
- `ice_agent_base_respawn_delay`: `10.0` (Seconds before a neutralized ICE agent respawns)

## 4. Maze Generation
Levels are generated using the assigned external `A-Maze-ing` package (`MazeGenerator`) without modifying its source code:
- The generator is always invoked with `perfect=False` to produce loops and interconnected corridors suitable for Pac-Man gameplay.
- Level 1 uses a fixed seed (`42` by default) for reproducible testing; all subsequent levels use random seeds.
- `MazeAdapter` wraps the external interface, interprets bitmask wall cells (`1=N, 2=E, 4=S, 8=W, 15=closed`), handles safe player spawning around the central `42` pattern, and catches generator errors cleanly.

## 5. Highscore System
The persistent highscore system maintains the Top 10 Breach Records:
- **Storage:** Saved locally in a JSON file configured via `highscore_filename`. JSON was chosen for portability, zero external dependencies, and easy inspection.
- **Robustness:** Missing, unreadable, or corrupted files are handled gracefully by initializing an empty leaderboard without crashing.
- **Format:** Player names allow up to 10 characters (alphanumeric characters and spaces only); scores are non-negative integers. Scores are loaded on startup, displayed in the Main Menu, and updated upon Victory or Game Over.

## 6. Implementation
The application runs on a state machine (`Main Menu`, `Playing`, `Paused`, `Victory`, `Game Over`).
- **Graphics:** Built using `Pygame`, strictly restricted to rendering and input primitives that have direct equivalents in the MLX library (window creation, surface blitting, basic drawing, text rendering, and keyboard events). All collision detection, timing, and physics are implemented in pure Python.
- **Error Handling:** All file I/O uses context managers (`with`) via `ManIO`, and all runtime errors are handled with `try-except` blocks and clean shutdown routines (`exits.py`)—no raw Python tracebacks.
- **Backdoor (Cheat Mode):** Implemented for peer-review testing without conflicting with `WASD`/arrow controls:
  - `F1`: **Invincibility** (Spider loses no lives; ICE agents cannot harm the player).
  - `F2`: **Level Skip** (Immediately clears the current subnet and advances to the next).
  - `F3`: **ICE Freeze** (Freezes all ICE agents in place).
  - `F4`: **Extra Life** (Adds one additional life).
  - `F5`: **Speed Boost** (Increases Spider movement speed).

## 7. General Software Architecture
The codebase is strictly modular, separating data models (`Entities`), game logic (`Managers`), rendering (`GFX`), and external integrations/helpers (`Utils`).

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'clusterBkg': 'transparent', 'clusterBorder': '#555555', 'lineColor': '#00E5FF'}}}%%
classDiagram
    namespace Entities {
        class Spider {
            +int lives
            +int score
            +float x
            +float y
            +move(direction)
            +lose_life()
        }

        class IceAgent {
            +float x
            +float y
            +string color
            +bool is_vulnerable
            +chase_spider()
            +flee()
        }

        class DataNode {
            +int x
            +int y
            +int point_value
            +string node_type
            +collect()
        }

        class Config {
            +list levels
            +int lives
            +string highscore_filename
        }

        class BreachRecord {
            +string name
            +int score
        }
    }
    style Spider fill:#E3F2FD,stroke:#1565C0,stroke-width:2px,color:#000000
    style IceAgent fill:#E3F2FD,stroke:#1565C0,stroke-width:2px,color:#000000
    style DataNode fill:#E3F2FD,stroke:#1565C0,stroke-width:2px,color:#000000
    style Config fill:#E3F2FD,stroke:#1565C0,stroke-width:2px,color:#000000
    style BreachRecord fill:#E3F2FD,stroke:#1565C0,stroke-width:2px,color:#000000

    namespace Managers {
        class ManApp {
            +string current_state
            +int current_level
            +float remaining_time
            +run()
            +quit()
        }

        class ManPhysics {
            +check_collisions()
            +update_positions(delta_time)
        }

        class ManSubnet {
            +build_level(level_cfg)
            +spawn_entities()
        }

        class ManInput {
            +poll_events(state)
            +get_buffered_direction()
        }

        class ManMenu {
            +int selected_index
            +navigate_up()
            +navigate_down()
            +select_option()
        }

        class ManConfig {
            +load_config(filepath)
            -clamp_defaults()
        }

        class ManHighscore {
            +list records
            +load_scores()
            +save_score(name, score)
        }

        class ManIO {
            +read_json_with_comments(path)
            +write_json(path, data)
        }
    }
    style ManApp fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#000000
    style ManPhysics fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#000000
    style ManSubnet fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#000000
    style ManInput fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#000000
    style ManMenu fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#000000
    style ManConfig fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#000000
    style ManHighscore fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#000000
    style ManIO fill:#FFF3E0,stroke:#E65100,stroke-width:2px,color:#000000

    namespace GFX {
        class GfxScreen {
            +int width
            +int height
            +clear()
            +render()
        }

        class GfxSubnet {
            +draw_walls(grid)
        }

        class GfxSpider {
            +draw(spider)
        }

        class GfxIceAgent {
            +draw(agent)
        }

        class GfxDataNode {
            +draw(node)
        }

        class GfxHud {
            +draw(score, lives, level, time)
        }

        class GfxMenu {
            +draw(options, selected)
        }

        class GfxSprites {
            +dict assets
            +load(path)
            +get(sprite_id)
        }
    }
    style GfxScreen fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#000000
    style GfxSubnet fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#000000
    style GfxSpider fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#000000
    style GfxIceAgent fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#000000
    style GfxDataNode fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#000000
    style GfxHud fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#000000
    style GfxMenu fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#000000
    style GfxSprites fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#000000

    namespace Utils {
        class MazeAdapter {
            +list grid
            +generate(width, height, seed)
            +can_move(x, y, direction)
            +get_safe_center()
        }

        class Backdoor {
            +bool invincibility
            +bool freeze_ice
            +bool speed_boost
            +toggle(feature)
        }

        class Exits {
            +clean_exit(code)
            +fatal_exit(message)
        }
    }
    style MazeAdapter fill:#F3E5F5,stroke:#6A1B9A,stroke-width:2px,color:#000000
    style Backdoor fill:#F3E5F5,stroke:#6A1B9A,stroke-width:2px,color:#000000
    style Exits fill:#F3E5F5,stroke:#6A1B9A,stroke-width:2px,color:#000000

    %% Main application orchestrates managers and screen
    ManApp --> ManPhysics
    ManApp --> ManSubnet
    ManApp --> ManInput
    ManApp --> ManMenu
    ManApp --> ManConfig
    ManApp --> ManHighscore
    ManApp --> GfxScreen
    ManApp --> Backdoor
    ManApp ..> Exits : shutdown on error

    %% Persistence layer
    ManConfig ..> ManIO : reads config
    ManConfig --> Config : creates
    ManHighscore ..> ManIO : reads/writes scores
    ManHighscore --> BreachRecord : manages

    %% Level generation and physics
    ManSubnet --> MazeAdapter : wraps A-Maze-ing
    ManPhysics --> Spider
    ManPhysics --> IceAgent
    ManPhysics --> DataNode
    ManPhysics ..> MazeAdapter : checks bitmask walls

    %% Screen composition
    GfxScreen *-- GfxSubnet
    GfxScreen *-- GfxSpider
    GfxScreen *-- GfxIceAgent
    GfxScreen *-- GfxDataNode
    GfxScreen *-- GfxHud
    GfxScreen *-- GfxMenu

    %% Renderers read entity states and sprites
    GfxSubnet ..> MazeAdapter : reads grid
    GfxSpider ..> Spider : reads state
    GfxIceAgent ..> IceAgent : reads state
    GfxDataNode ..> DataNode : reads state
    GfxHud ..> Spider : reads score/lives
    GfxSpider ..> GfxSprites
    GfxIceAgent ..> GfxSprites
    GfxDataNode ..> GfxSprites

    %% Backdoor modifies gameplay entities
    Backdoor ..> Spider : modifies
    Backdoor ..> IceAgent : freezes
```

## 8. Project Management
We followed an agile workflow driven by GitHub's native project tools:
- **Issue Tracking & Kanban:** GitHub Projects was used to manage the backlog, track bugs, and coordinate implementation milestones.
- **Version Control:** Feature branching, pull requests, and peer reviews were enforced to keep the codebase clean and consistent.
- **Documentation:** Full project management evidence—including the timeline, risk analysis, task delegation, and acceptance test plan—is located in the [project_management](./project_management) directory at the root of this repository.

## 9. Resources
- **Python Typing Documentation:** https://docs.python.org/3/library/typing.html
- **PEP 257 (Docstrings):** https://peps.python.org/pep-0257/
- **Mermaid Documentation:** https://mermaid.js.org
- **Pygame Documentation:** https://www.pygame.org/docs/
- **AI Usage Disclaimer:** Artificial Intelligence was used during the development of this project strictly for educational support. AI assisted in:
  - Architecture and module structure discussion.
  - Visual design and terminology discussion.
  - Refactoring and documentation suggestions.

  All AI-generated suggestions were manually reviewed, refactored, and thoroughly analyzed by the team before integration.