from langchain_community.vectorstores import FAISS

from app.core.logger import logger

import os


class VectorService:

    VECTOR_DB_PATH = (
        "vectorstore/faiss_index"
    )

    INDEX_FILE = (
        "vectorstore/faiss_index/index.faiss"
    )

    @staticmethod
    def create_or_load_vectorstore(
        chunks,
        embeddings
    ):

        try:

            # -----------------------------
            # Ensure vectorstore folder exists
            # -----------------------------

            os.makedirs(
                "vectorstore",
                exist_ok=True
            )

            # -----------------------------
            # LOAD EXISTING FAISS
            # ONLY if index.faiss exists
            # -----------------------------

            if os.path.exists(
                VectorService.INDEX_FILE
            ):

                vectorstore = FAISS.load_local(

                    VectorService.VECTOR_DB_PATH,

                    embeddings,

                    allow_dangerous_deserialization=True
                )

                logger.info(
                    "Existing FAISS loaded"
                )

                # Add new chunks
                vectorstore.add_documents(
                    chunks
                )

                logger.info(
                    "New chunks added"
                )

            else:

                # -----------------------------
                # CREATE NEW FAISS
                # -----------------------------

                vectorstore = (
                    FAISS.from_documents(

                        documents=chunks,

                        embedding=embeddings
                    )
                )

                logger.info(
                    "New FAISS created"
                )

            # -----------------------------
            # SAVE FAISS
            # -----------------------------

            vectorstore.save_local(
                VectorService.VECTOR_DB_PATH
            )

            logger.info(
                "FAISS saved successfully"
            )

            return vectorstore

        except Exception as e:

            logger.error(
                f"Vectorstore error: {e}"
            )

            raise Exception(
                f"Failed to process vectorstore: {str(e)}"
            )

    @staticmethod
    def load_vectorstore(
        embeddings
    ):

        if not os.path.exists(
            VectorService.INDEX_FILE
        ):

            raise Exception(
                "Vectorstore not found"
            )

        vectorstore = FAISS.load_local(

            VectorService.VECTOR_DB_PATH,

            embeddings,

            allow_dangerous_deserialization=True
        )

        return vectorstore