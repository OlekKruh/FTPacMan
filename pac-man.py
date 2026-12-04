import sys
from src.utils.exits import error_exit
from src.utils.logger import log
from src.managers.man_app import game_loop


def main() -> None:
    log.info(f"Application started with args: {sys.argv[1:]}")

    match len(sys.argv):
        case 2:
            if sys.argv[1] == "config.json":
                log.info("Config validated, entering game_loop")
                game_loop()
            else:
                error_exit(f"Wrong argument: '{sys.argv[1]}'")
        case _:
            error_exit(f"Wrong number of arguments: {len(sys.argv) - 1}")


if __name__ == "__main__":
    main()
