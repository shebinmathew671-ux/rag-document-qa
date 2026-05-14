from app.services.embedding_service import (
    EmbeddingService
)

from app.services.vector_service import (
    VectorService
)


class RetrievalService:

    @staticmethod
    def retrieve_documents(
        query: str,
        k: int = 5
    ):

        embeddings = (
            EmbeddingService.load_embeddings()
        )

        vectorstore = (
            VectorService.load_vectorstore(
                embeddings
            )
        )

        docs = (
            vectorstore.similarity_search(
                query,
                k=k
            )
        )

        return docs