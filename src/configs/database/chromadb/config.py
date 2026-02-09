import os


class ChromaDBConfig:
    @staticmethod
    def host() -> str:
        return os.getenv("CHROMADB_HOST")

    @staticmethod
    def port() -> int:
        return int(os.getenv("CHROMADB_PORT"))
