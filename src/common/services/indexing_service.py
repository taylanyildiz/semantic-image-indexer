from chromadb import Collection, QueryResult
import os
from pathlib import Path
from common.logs.logger import Logger
from chromadb.utils.data_loaders import ImageLoader
from typing import Dict, Any


class IndexingService:
    def __init__(self, collection: Collection):
        self.collection = collection
        self.logger = Logger(name="indexing-service")

    def process_and_store(self, path_str: str, /):
        path: Path = Path(path_str)
        if path.is_file():
            if path.suffix.lower() in [".jpg", ".jpeg", ".png"]:
                self.collection.add(
                    ids=[path_str],
                    uris=[path_str],
                )
            else:
                self.logger.error(f"Invalid File Format, {path.suffix}")
        else:
            image_paths: list[str] = [
                os.path.join(path, file_path)
                for file_path in os.listdir(path)
                if Path(file_path).suffix.lower() in [".jpg", ".jpeg", ".png"]
            ]
            self.logger.info(f"Images {len(image_paths)}")
            self.collection.add(
                ids=[path for path in image_paths],
                uris=[path for path in image_paths],
            )

    def search(self, path_str: str, /) -> Dict[str, Any]:
        loader = ImageLoader()
        images = loader([path_str])
        result: QueryResult = self.collection.query(
            query_images=images,
            n_results=3,
        )
        ids: list = result.get("ids")
        distance: list = result.get("distances")
        return result
