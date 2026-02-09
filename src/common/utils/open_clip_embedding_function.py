from common.models import Animal
from chromadb.utils.embedding_functions import EmbeddingFunction
from typing import Optional
import torch
import open_clip
import numpy as np
from PIL import Image
from common.interfaces import AIProvider
from common.logs.logger import Logger


class OpenCLIPEmbeddingFunction(EmbeddingFunction):
    def __init__(
        self,
        model_name: Optional[str] = None,
        pretrained: Optional[str] = None,
        ai_provider: Optional[AIProvider] = None,
    ):
        self.logger = Logger("open-clip-embedding-function")
        self.ai_provider = ai_provider
        self.device: str = self.get_device()

        model_name = model_name or "ViT-H-14"
        pretrained = pretrained or "laion2b_s32b_b79k"

        self.model, _, self.preprocess = open_clip.create_model_and_transforms(
            model_name=model_name,
            pretrained=pretrained,
            device=self.device,
        )
        self.tokenizer = open_clip.get_tokenizer(model_name)
        self.model.eval()

    def __call__(self, input: list):
        embeddings: list = []
        with torch.no_grad():
            for img in input:
                if isinstance(img, np.ndarray):
                    pil_img = Image.fromarray(img.astype("uint8"), "RGB")
                else:
                    pil_img = img

                image = self.preprocess(pil_img).unsqueeze(0).to(self.device)
                image_features = self.model.encode_image(image)

                if self.ai_provider:
                    try:
                        animal: Animal = self.ai_provider.generate_caption(img)
                        self.logger.info(animal)
                        text_tokens = self.tokenizer([animal.description]).to(
                            self.device
                        )
                        text_features = self.model.encode_text(text_tokens)
                        text_features /= text_features.norm(dim=-1, keepdim=True)
                        image_features = (0.8 * image_features) + (0.2 * text_features)
                    except Exception:
                        pass

                image_features /= image_features.norm(dim=-1, keepdim=True)
                embeddings.append(image_features.cpu().numpy().flatten().tolist())
        return embeddings

    def get_device(self) -> str:
        if torch.cuda.is_available():
            return "cuda"
        elif torch.backends.mps.is_available():
            return "mps"  # Apple Silicon

        return "cpu"
