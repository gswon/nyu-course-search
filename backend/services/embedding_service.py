from sentence_transformers import SentenceTransformer
import numpy as np

class EmbeddingService:
    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            # Custom Model Path
            cache_folder = "/Users/gangwon/Documents/llm_models"
            print(f"Loading embedding model (all-mpnet-base-v2) from {cache_folder}...")
            
            cls._instance = super(EmbeddingService, cls).__new__(cls)
            cls._model = SentenceTransformer('all-mpnet-base-v2', cache_folder=cache_folder)
            print("Model loaded successfully.")
        return cls._instance

    def get_embedding(self, text: str) -> np.ndarray:
        return self._model.encode(text)

    def get_embeddings(self, texts: list[str]) -> np.ndarray:
        return self._model.encode(texts)
