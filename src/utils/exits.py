import sys
import pygame
from typing import NoReturn
from src.utils.logger import log


def error_exit(message: str, exc_info: bool = False) -> NoReturn:
    """
    Terminates the program execution with an error code (1).

    Prints a custom error message to the console before exiting.
    Used to handle critical failures, such as invalid command-line
    arguments or file reading errors.

    Args:
        message (str): The text describing the cause of the error.
    """
    log.critical(f"Error Exit >>> {message}", exc_info=exc_info, stacklevel=2)

    if pygame.get_init():
        pygame.quit()
    sys.exit(1)


# def warning(message: str, exc_info: bool = False) -> None:
#     """
#     Logs a non-critical warning message to the console.
#
#     Used to inform the user about non-fatal issues, such as missing
#     or invalid configuration keys that are being replaced by safe default values.
#
#     Args:
#         message (str): The text describing the warning.
#     """
#     log.warning(f"Warning >>> {message}", exc_info=exc_info, stacklevel=2)


def norm_exit() -> NoReturn:
    """
    Terminates the program execution gracefully with a success code (0).

    Prints a farewell message to the console before exiting. Used when the
    application is closed intentionally without any errors.
    """
    log.info(f"Program closed. Have a nice day.", stacklevel=2)
    if pygame.get_init():
        pygame.quit()
    sys.exit(0)
