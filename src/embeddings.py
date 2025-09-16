from sentence_transformers import SentenceTransformer
import numpy as np
from pathlib import Path
import pickle
from typing import List, Dict
from .config import config

class EmbeddingGenerator:
    def __init__(self):
        self.model = SentenceTransformer(config["model_config"]["embedding_model"])
        self.storage_dir = Path(config["embedding_config"]["storage_directory"])
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for a list of text chunks."""
        return self.model.encode(texts, batch_size=config["embedding_config"]["batch_size"])

    def save_embeddings(self, embeddings: np.ndarray, metadata: Dict, name: str):
        """Save embeddings and their metadata to disk."""
        save_path = self.storage_dir / f"{name}.pkl"
        with open(save_path, "wb") as f:
            pickle.dump({"embeddings": embeddings, "metadata": metadata}, f)

    def load_embeddings(self, name: str) -> Dict:
        """Load embeddings and metadata from disk."""
        load_path = self.storage_dir / f"{name}.pkl"
        with open(load_path, "rb") as f:
            return pickle.load(f)

    def find_similar_chunks(self, query: str, embeddings: np.ndarray, texts: List[str], top_k: int = 3) -> List[str]:
        """Find the most similar text chunks to a query."""
        query_embedding = self.model.encode([query])[0]
        similarities = np.dot(embeddings, query_embedding)
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        return [texts[i] for i in top_indices]