import inspect
from src.utils.exits import error_exit


def log_location() -> str | None:
    """
    Determines the class and function name of the caller.

    Returns:
        str: A formatted string indicating the caller's location
             (e.g., '>>> Location: MyClass.my_method').
    """
    frame = inspect.currentframe()
    try:
        if frame and frame.f_back:
            caller_frame = frame.f_back
            try:
                func_name = caller_frame.f_code.co_name
                self_obj = caller_frame.f_locals.get("self")
                class_name = self_obj.__class__.__name__ if self_obj else "StaticOrGlobal"
                return f">>> Location: {class_name}.{func_name}"
            finally:
                del caller_frame
        else:
            error_exit("Critical Error -> log_location (cannot inspect caller frame)")
    finally:
        del frame
