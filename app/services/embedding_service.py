from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)


class EmbeddingService:

    @staticmethod
    def load_embeddings():

        embeddings = HuggingFaceEmbeddings(

            model_name=(
                "sentence-transformers/"
                "all-MiniLM-L6-v2"
            )
        )

        return embeddings