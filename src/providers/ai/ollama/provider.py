from ollama import Client
from configs.ai import OllamaConfig
import json
import base64
from io import BytesIO
import numpy as np
from PIL import Image
from common.models import Animal
from common.interfaces import AIProvider
from pathlib import Path
from typing import Union


class OllamaProvider(AIProvider):
    def __init__(self):
        self.client = Client(
            host=OllamaConfig.host(),
            headers={
                "Authorization": f"Bearer {OllamaConfig.api_key()}",
            },
        )

    def generate_caption(
        self,
        image_data: Union[Path, str, np.ndarray, Image.Image],
    ) -> Animal:
        processed_images = []

        if isinstance(image_data, (np.ndarray, Image.Image)):
            # Raw image datayı Base64'e çevir
            if isinstance(image_data, np.ndarray):
                pil_img = Image.fromarray(image_data.astype("uint8"), "RGB")
            else:
                pil_img = image_data

            buffered = BytesIO()
            pil_img.save(buffered, format="JPEG")
            img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
            processed_images.append(img_str)
        else:
            # Path veya string ise doğrudan gönder
            processed_images.append(str(image_data))
        response = self.client.generate(
            model=OllamaConfig.model(),
            prompt="Analyze this animal for metadata extraction. Return JSON only: species, primary_color, pattern, ear_tipped, collar, fur_length, notable_features, health_urgency.",
            images=processed_images,
            format="json",
            stream=False,
            think=False,
        )
        metadata = json.loads(response["response"])
        return Animal(**metadata)
