from providers.ai import OllamaProvider
from common.logs.logger import Logger

logger = Logger("ollama-test")

def test():
    ollama: OllamaProvider = OllamaProvider()
    result = ollama.generate_caption("test.jpg")
    logger.info(f"Result: {result}")
    