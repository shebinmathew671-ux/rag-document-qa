from langchain_community.document_loaders import PyPDFLoader

from app.core.logger import logger


class PDFService:

    @staticmethod
    def load_pdf(
        pdf_path: str
    ):

        try:

            loader = PyPDFLoader(
                pdf_path
            )

            documents = loader.load()

            logger.info(
                f"Loaded PDF: {pdf_path}"
            )

            return documents

        except Exception as e:

            logger.error(
                f"PDF loading failed: {e}"
            )

            raise Exception(
                "Failed to load PDF"
            )