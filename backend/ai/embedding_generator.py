import os
import numpy as np

from sentence_transformers import SentenceTransformer

from backend.database.connection import SessionLocal
from backend.database.models import Candidate


class EmbeddingGenerator:

    def __init__(self):

        print("\nLoading Sentence Transformer Model...")

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        print("Model Loaded Successfully.")

    # ---------------------------------------------------------
    # Convert Candidate into AI Document
    # ---------------------------------------------------------

    def build_candidate_text(self, candidate):

        text = f"""
Job Role:
{candidate.job_role}

Skills:
{candidate.skills}

Experience:
{candidate.experience} Years

Education:
{candidate.education}

University:
{candidate.university}

Current Company:
{candidate.current_company}

Location:
{candidate.location}

Resume Summary:
{candidate.resume_summary}
"""

        return text.strip()

    # ---------------------------------------------------------
    # Generate Embeddings
    # ---------------------------------------------------------

    def generate(self):

        db = SessionLocal()

        try:

            candidates = db.query(Candidate).all()

            print(f"\nTotal Candidates : {len(candidates)}")

            documents = []
            candidate_ids = []

            print("\nPreparing Candidate Documents...")

            for candidate in candidates:

                documents.append(
                    self.build_candidate_text(candidate)
                )

                candidate_ids.append(
                    candidate.id
                )

            print("Documents Prepared.")

            print("\nGenerating Embeddings...")

            embeddings = self.model.encode(

                documents,

                show_progress_bar=True,

                convert_to_numpy=True,

                normalize_embeddings=True

            )

            print("Embeddings Generated.")

            # ---------------------------------------------
            # Create folder if missing
            # ---------------------------------------------

            os.makedirs(
                "backend/embeddings",
                exist_ok=True
            )

            np.save(

                "backend/embeddings/candidate_embeddings.npy",

                embeddings

            )

            np.save(

                "backend/embeddings/candidate_ids.npy",

                np.array(candidate_ids)

            )

            print("\n=====================================")
            print("Embedding Generation Completed")
            print("=====================================")

            print(
                f"Embeddings Shape : {embeddings.shape}"
            )

            print(
                f"Candidate IDs : {len(candidate_ids)}"
            )

            print(
                "\nSaved Files:"
            )

            print(
                "backend/embeddings/candidate_embeddings.npy"
            )

            print(
                "backend/embeddings/candidate_ids.npy"
            )

        finally:

            db.close()


if __name__ == "__main__":

    generator = EmbeddingGenerator()

    generator.generate()