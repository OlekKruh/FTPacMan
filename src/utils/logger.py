import json
import logging
from datetime import datetime
from pathlib import Path


class JsonFormatter(logging.Formatter):
    """JSON format for logging"""
    def format(self, record: logging.LogRecord) -> str:
        log_data = {
            "timestamp": self.formatTime(record, "%Y-%m-%d %H:%M:%S"),
            "level": record.levelname,
            "file": record.filename,
            "function": record.funcName,
            "line": record.lineno,
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data, ensure_ascii=False)


class InfoAndDebugFilter(logging.Filter):
    """Filter for DEBUG & INFO."""
    def filter(self, record: logging.LogRecord) -> bool:
        return record.levelno <= logging.INFO


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("GameLogger")
    logger.setLevel(logging.DEBUG)

    # Prevent of duplication on reimport
    if logger.handlers:
        return logger

    # File name generation: logs/YYYY-mm-dd_HH-MM-SS
    session_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    session_dir = Path("logs") / session_time
    session_dir.mkdir(parents=True, exist_ok=True)

    json_formatter = JsonFormatter()

    # 1. File for DEBUG & INFO
    info_handler = logging.FileHandler(session_dir / "info.jsonl", mode="w", encoding="utf-8")
    info_handler.setLevel(logging.DEBUG)
    info_handler.addFilter(InfoAndDebugFilter())
    info_handler.setFormatter(json_formatter)

    # 2. File for WARNING, ERROR & CRITICAL
    error_handler = logging.FileHandler(session_dir / "errors.jsonl", mode="w", encoding="utf-8")
    error_handler.setLevel(logging.WARNING)
    error_handler.setFormatter(json_formatter)

    logger.addHandler(info_handler)
    logger.addHandler(error_handler)

    return logger


log = setup_logger()
