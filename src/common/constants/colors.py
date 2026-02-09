class Colors:
    _PREFIX = "\x1b["

    GREY = _PREFIX + "38m"
    RED = _PREFIX + "31m"
    GREEN = _PREFIX + "32m"
    YELLOW = _PREFIX + "93m"
    BLUE = _PREFIX + "34m"
    RESET = _PREFIX + "0m"

    def bold(color: str):
        return color + "\033[1m"
