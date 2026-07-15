import faiss
import numpy as np

from sentence_transformers import SentenceTransformer


class SemanticSearch:

    def __init__(self):

        print("\nLoading Semantic Search Engine...")

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.index = faiss.read_index(
            "backend/embeddings/faiss.index"
        )

        self.ids = np.load(
            "backend/embeddings/candidate_ids.npy"
        )

        print(
            f"Semantic Index Loaded ({self.index.ntotal} candidates)"
        )

    def search(
        self,
        text,
        top_k=300
    ):

        embedding = self.model.encode(
            [text],
            convert_to_numpy=True,
            normalize_embeddings=True
        ).astype("float32")

        scores, indexes = self.index.search(
            embedding,
            top_k
        )

        candidate_ids = []

        for idx in indexes[0]:

            if idx == -1:
                continue

            candidate_ids.append(
                int(self.ids[idx])
            )

        return candidate_ids