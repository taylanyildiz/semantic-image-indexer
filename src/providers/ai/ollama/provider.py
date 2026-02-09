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
from common.logs.logger import Logger


class OllamaProvider(AIProvider):
    def __init__(self):
        self.logger = Logger(name="ollama-provider", file="ollama-provider")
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

        if isinstance(image_data, (Path, str)):
            pil_img = Image.open(image_data)
        elif isinstance(image_data, np.ndarray):
            pil_img = Image.fromarray(image_data[..., ::-1])  # BGR to RGB basit çevrim
        else:
            pil_img = image_data

        buffered = BytesIO()
        pil_img.save(buffered, format="JPEG")
        img_bytes = buffered.getvalue()

        response = self.client.generate(
            model=OllamaConfig.model(),
            prompt=(
                "You are an expert biological image analyst. Your task is to identify the main subject in the image strictly based on visual evidence. "
                "STEP 1: IDENTIFY THE CATEGORY"
                "- Is the subject a HUMAN? If yes, set species='Human', breed='N/A'."
                "- Is the subject an ANIMAL? If yes, identify the species accurately (e.g., Felis catus, Canis lupus)."
                "- Is the subject an OBJECT? If yes, describe it."
                "STEP 2: DETAILED ANALYSIS (Only if Animal)"
                "- If it is a CAT: Assume 'Domestic Shorthair' unless specific purebred traits are undeniable. "
                "- Do NOT hallucinate animals if the image shows a person."
                "Return a valid JSON object with the following keys:"
                "- species: ('Human', 'Felis catus', 'American Wirehair', 'Canis lupus', etc.)"
                "- breed: (If human: 'N/A'. If animal: 'Domestic Shorthair', 'Persian', etc.)"
                "- primary_color: (Dominant color of fur/skin/clothing)"
                "- pattern: (e.g., Tabby, Solid, Clothing pattern)"
                "- ear_tipped: (boolean, usually False for humans/pets)"
                "- collar: (boolean, or False if human)"
                "- fur_length: (If human: 'N/A' or hair length. If animal: Short/Medium/Long)"
                "- notable_features: (list of visible traits, e.g., 'Holding a cup', 'Wears a black jacket', 'Striped fur')"
                "- health_urgency: (Low/Medium/High)"
            ),
            images=[img_bytes],
            format="json",
            stream=False,
        )
        raw_response = response.get("response", "")
        self.logger.info(f"Ollama Raw Response -> {raw_response}")

        try:
            metadata = json.loads(raw_response)
            if metadata.get("species") == "Human":
                self.logger.warning(
                    "Human detected in the image, Animal record will not be created."
                )
                return None
            return Animal(**metadata)
        except json.JSONDecodeError as e:
            self.logger.error(f"Failed to parse JSON. Cleaned response: {raw_response}. Error: {e}")
            return None
        except Exception as e:
            self.logger.error(f"Error processing metadata: {e}")
            return None
