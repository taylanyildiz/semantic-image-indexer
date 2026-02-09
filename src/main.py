from configs.app import AppConfig
from dotenv import load_dotenv
from common.logs.logger import Logger
from providers.database import ChromaDBProvider
from chromadb import Collection
from common.services import IndexingService
from providers.ai import OllamaProvider

load_dotenv()


def main():
    logger: Logger = Logger(name="main", file="main")
    logger.banner("🚀 Application Starting...")
    logger.info(f"Application Name: {AppConfig.name()}")
    logger.info(f"Application Version: {AppConfig.version()}")

    # Ollama provider
    ollama_provider: OllamaProvider = OllamaProvider()
    animal = ollama_provider.generate_caption("assets/images/cat-4/IMG_0206.jpeg")
    logger.info(animal)

    # # Chromadb
    # chromadb: ChromaDBProvider = ChromaDBProvider(ai_provider=ollama_provider)
    # chromadb.connection()

    # # Collection
    # collection: Collection = chromadb.collection(name="animal-001")

    # # Indexing service
    # indexing: IndexingService = IndexingService(collection)

    # # # Store images
    # # indexing.process_and_store(
    # #     "assets/images/cat-4",
    # # )

    # # Searching 1
    # result1 = indexing.search(
    #     "assets/images/cat-1/80FB62DA-C2F5-4946-AC65-C3081D484C53_4_5005_c.jpeg"
    # )

    # # Searching 2
    # result2 = indexing.search(
    #     "assets/images/cat-1/778F1ABA-1E0B-4F2D-8D9D-F9AFEAE167D4_4_5005_c.jpeg"
    # )

    # # Searching 3
    # result3 = indexing.search("assets/images/cat-4/IMG_0208.jpeg")

    # print(f"Result: 1 {result1}")
    # print(f"Result: 2 {result2}")
    # print(f"Result: 2 {result3}")


if __name__ == "__main__":
    main()
