from common.interfaces import AIProvider
import chromadb
from chromadb import Collection, ClientAPI
from configs.database import ChromaDBConfig
from common.logs.logger import Logger
from common.models import HealthCheck
from chromadb.utils.data_loaders import ImageLoader
from typing import Optional
from common.utils import OpenCLIPEmbeddingFunction


class ChromaDBProvider:
    def __init__(self,ai_provider: Optional[AIProvider]):
        self.host = ChromaDBConfig.host()
        self.port = ChromaDBConfig.port()
        self.logger = Logger(name="ChromaDB")
        self.logger.info(f"ChromaDB Host: {self.host}")
        self.logger.info(f"ChromaDB Port: {self.port}")
        self.client: Optional[ClientAPI] = None
        self.ai_provider = ai_provider

    def connection(self) -> ClientAPI:
        self.client = chromadb.HttpClient(
            host=self.host,
            port=self.port,
        )
        self.logger.info(f"Chromadb Connected Successfully {self.host}:{self.port}")
        return self.client

    def health_check(self) -> HealthCheck:
        try:
            response: int = self.client.heartbeat()
            return HealthCheck(status=True, data=response)
        except Exception as e:
            self.logger.error(f"Health Check Failed: {e}")
            return HealthCheck(status=False, data=None)

    def collection(self, *, name: str) -> Collection:
        self.logger.info(f"ChromaDB Collection: {name}")
        return self.client.get_or_create_collection(
            name,
            embedding_function=OpenCLIPEmbeddingFunction(ai_provider=self.ai_provider),
            data_loader=ImageLoader(),
        )
