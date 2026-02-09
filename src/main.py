from configs.app import AppConfig
from dotenv import load_dotenv
from common.logs.logger import Logger
from providers.database import ChromaDBProvider
from chromadb import Collection
from common.services import IndexingService

load_dotenv()


def main():
    logger: Logger = Logger(name="main")
    logger.banner("🚀 Application Starting...")
    logger.info(f"Application Name: {AppConfig.name()}")
    logger.info(f"Application Version: {AppConfig.version()}")

    # Chromadb
    chromadb: ChromaDBProvider = ChromaDBProvider()
    chromadb.connection()

    # Collection
    collection: Collection = chromadb.collection(name="test-001")

    # Indexing service
    indexing: IndexingService = IndexingService(collection)

    # Store images
    indexing.process_and_store("assets/images/cat-1")

    # Searching
    result1 = indexing.search(
        "assets/images/cat-1/6A27C8C0-4613-4441-9D7B-EB541160041C_4_5005_c.jpeg"
    )
    result2 = indexing.search(
        "assets/images/cat-1/C110BA7B-C1AA-43DB-8DE7-A1F8BBA079FC_4_5005_c.jpeg"
    )

    print(f"Result: 1 {result1}")
    print(f"Result: 2 {result2}")


if __name__ == "__main__":
    main()
