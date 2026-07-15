import faiss
import numpy as np
import os


class FAISSIndex:

    def __init__(self):

        self.embedding_file = "backend/embeddings/candidate_embeddings.npy"

        self.index_file = "backend/embeddings/faiss.index"

    def build(self):

        print("\nLoading Embeddings...")

        embeddings = np.load(
            self.embedding_file
        ).astype("float32")

        print(
            f"Embeddings Loaded : {embeddings.shape}"
        )

        dimension = embeddings.shape[1]

        print(
            f"Embedding Dimension : {dimension}"
        )

        index = faiss.IndexFlatIP(
            dimension
        )

        index.add(
            embeddings
        )

        os.makedirs(
            "backend/embeddings",
            exist_ok=True
        )

        faiss.write_index(
            index,
            self.index_file
        )

        print("\n=====================================")
        print("FAISS Index Created Successfully")
        print("=====================================")

        print(
            f"Total Indexed Candidates : {index.ntotal}"
        )

        print(
            f"Saved : {self.index_file}"
        )


if __name__ == "__main__":

    FAISSIndex().build()