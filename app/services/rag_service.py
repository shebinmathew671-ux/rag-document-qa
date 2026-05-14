from app.services.retrieval_service import (
    RetrievalService
)

from app.services.llm_service import (
    LLMService
)


class RAGService:

    @staticmethod
    def ask_question(
        query: str
    ):

        docs = (
            RetrievalService.retrieve_documents(
                query
            )
        )

        context = "\n\n".join(
            [
                doc.page_content
                for doc in docs
            ]
        )

        prompt = f"""
You are a helpful AI assistant for document question answering.

Use the provided context to answer the question accurately.

If the context contains related information,
use reasoning to generate a helpful answer.

Only say "I could not find the answer in the document"
if the answer is completely unrelated to the context.

Context:
{context}

Question:
{query}

Answer:
"""

        llm = LLMService.load_llm()

        response = llm.invoke(prompt)

        return {
            "answer": response.content,
            "sources": [
                doc.page_content[:200]
                for doc in docs
            ]
        }