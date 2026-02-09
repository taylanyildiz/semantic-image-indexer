from chromadb.utils.embedding_functions import EmbeddingFunction
from typing import Optional
import torch
import open_clip
import numpy as np
from PIL import Image


class OpenCLIPEmbeddingFunction(EmbeddingFunction):
    def __init__(
        self,
        model_name: Optional[str] = None,
        pretrained: Optional[str] = None,
    ):
        self.device: str = self.get_device()

        model_name = model_name or "ViT-H-14"
        pretrained = pretrained or "laion2b_s32b_b79k"

        self.model, _, self.preprocess = open_clip.create_model_and_transforms(
            model_name=model_name,
            pretrained=pretrained,
            device=self.device,
        )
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
                image_features /= image_features.norm(dim=-1, keepdim=True)
                embeddings.append(image_features.cpu().numpy().flatten().tolist())
        return embeddings

    def get_device(self) -> str:
        if torch.cuda.is_available():
            return "cuda"
        elif torch.backends.mps.is_available():
            return "mps"  # Apple Silicon

        return "cpu"
