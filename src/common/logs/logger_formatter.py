import logging
from ..constants.colors import Colors
from .log_level import LogLevel


class _LogFormat:
    def __init__(self):
        self.format_str = (
            "%(asctime)s - %(levelname)s %(name)s -> %(message)s"
        )
        self.format = self.format_str + Colors.RESET

    def get(self, level: int) -> str:
        color = Colors.YELLOW
        match (level):
            case logging.DEBUG:
                color = Colors.GREY
            case logging.INFO:
                color = Colors.BLUE
            case logging.WARNING:
                color = Colors.YELLOW
            case logging.ERROR:
                color = Colors.RED
            case logging.CRITICAL:
                color = Colors.bold(Colors.RED)
            case LogLevel.SUCCESS.value:
                color = Colors.GREEN
        return color + self.format


class LoggerFormatter(logging.Formatter):
    def __init__(self):
        self.log_format = _LogFormat()
        logging.addLevelName(LogLevel.SUCCESS.value, LogLevel.SUCCESS.name)

    def format(self, record) -> str:
        _format = self.log_format.get(record.levelno)
        formatter = logging.Formatter(_format, datefmt="%Y-%m-%d %H:%M:%S")
        return formatter.format(record)
