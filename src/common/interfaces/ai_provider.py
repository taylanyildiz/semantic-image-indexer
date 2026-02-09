from abc import ABC, abstractmethod
from common.models import Animal
from pathlib import Path
from typing import Union
import numpy as np
from PIL.Image import Image

class AIProvider(ABC):
    @abstractmethod
    def generate_caption(self, image_path: Union[Path, str, np.ndarray, Image]) -> Animal:
        pass