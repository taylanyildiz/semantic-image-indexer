import logging
from .logger_formatter import LoggerFormatter
from typing import Optional
import sys
from .log_level import LogLevel


class Logger:
    def __init__(self, *, name: Optional[str] = None, file: Optional[str] = None):
        self.format = LoggerFormatter()
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(self.format)
        self.logger.addHandler(handler)

        if file:
            file_handler = logging.FileHandler(
                f"logs/{file}.log",
                encoding="utf-8",
                mode="a",
            )
            file_handler.setFormatter(self.format)
            self.logger.addHandler(file_handler)

    def success(self, message: str, *args, **kwargs):
        return self.logger.log(
            LogLevel.SUCCESS.value,
            message,
            *args,
            **kwargs,
        )

    def info(self, message: str, *args, **kwargs):
        return self.logger.info(
            message,
            *args,
            **kwargs,
        )

    def warning(self, message: str, *args, **kwargs):
        return self.logger.warning(
            message,
            *args,
            **kwargs,
        )

    def critical(self, message: str, *args, **kwargs):
        return self.logger.critical(
            message,
            *args,
            **kwargs,
        )

    def error(self, message: str, *args, **kwargs):
        return self.logger.error(
            message,
            *args,
            **kwargs,
        )

    def banner(self, message: str, char: str = "=", width: int = 80):
        border = char * width
        self.info(border)
        self.info(message.center(width))
        self.info(border)

    def separator(self, char: str = "-", width: int = 80):
        self.info(char * width)
