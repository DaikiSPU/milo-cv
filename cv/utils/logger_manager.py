import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

"""
Store / display the logs.
This class should be initialized just once.
"""
class LoggerManager:
    def __init__(self, log_dir: str, level: int) -> None:
        self._log_dir = Path(log_dir)
        self._log_dir.mkdir(parents=True, exist_ok=True)
        self._loggers: dict[str, logging.Logger] = {}

    """
    Set logger into a file or display in a console.
    """
    def set_logger(
            self, 
            name: str, 
            level: int = logging.INFO, 
            max_bytes: int = 10 * 1024 * 1024,
            backup_count: int = 5,
            console_output: bool = True
    ) -> None:
        if name in self._loggers:
            self.get_logger(name).error("Logger already registered.")
            raise ValueError(f"logger already registered: {name}")
        logger = logging.getLogger(name)
        logger.setLevel(level)
        logger.propagate = False
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] [%(name)s] %(message)s"
        )

        # configure file
        file_handler = RotatingFileHandler(
            self._log_dir / f"{name}.log",
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding="utf-8"
        )
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        # configure console
        if console_output:
            console = logging.StreamHandler()
            console.setLevel(level)
            console.setFormatter(formatter)
            logger.addHandler(console)

        # set a logger into loggers.
        self._loggers[name] = logger

    """
    Get logger to create logs.
    """
    def get_logger(self, name: str) -> logging.Logger | None:
        return self._loggers.get(name, None)



        