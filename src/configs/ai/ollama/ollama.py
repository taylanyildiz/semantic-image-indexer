import os


class OllamaConfig:
    @staticmethod
    def host() -> str:
        return os.getenv("OLLAMA_HOST", "http://localhost:11434")
    
    @staticmethod
    def api_key() -> str:
        return os.getenv("OLLAMA_API_KEY", "")

    @staticmethod
    def model() -> str:
        return os.getenv("OLLAMA_MODEL", "gpt-oss:120b-cloud")

    @staticmethod
    def timeout() -> int:
        return int(os.getenv("OLLAMA_TIMEOUT", "60"))
