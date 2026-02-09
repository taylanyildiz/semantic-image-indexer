import os


class AppConfig:
    @staticmethod
    def name() -> str:
        return os.getenv("APP_NAME")

    @staticmethod
    def version() -> float:
        return float(os.getenv("APP_VERSION"))
