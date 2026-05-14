from fastapi import (
    APIRouter,
    UploadFile,
    File
)

import shutil
import os

from app.services.pdf_service import (
    PDFService
)

from app.services.chunk_service import (
    ChunkService
)

from app.services.embedding_service import (
    EmbeddingService
)

from app.services.vector_service import (
    VectorService
)


router = APIRouter()


UPLOAD_DIR = "uploaded_docs"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    try:

        # -----------------------------
        # Validate file
        # -----------------------------

        if not file.filename.endswith(
            ".pdf"
        ):

            return {
                "error":
                "Only PDF files allowed"
            }

        # -----------------------------
        # Save uploaded PDF
        # -----------------------------

        file_path = os.path.join(
            UPLOAD_DIR,
            file.filename
        )

        with open(
            file_path,
            "wb"
        ) as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        # -----------------------------
        # Load PDF
        # -----------------------------

        documents = (
            PDFService.load_pdf(
                file_path
            )
        )

        # -----------------------------
        # Chunking
        # -----------------------------

        chunks = (
            ChunkService.split_documents(
                documents
            )
        )

        # -----------------------------
        # Embeddings
        # -----------------------------

        embeddings = (
            EmbeddingService.load_embeddings()
        )

        # -----------------------------
        # Vector Store
        # -----------------------------

        VectorService.create_or_load_vectorstore(
            chunks,
            embeddings
        )

        # -----------------------------
        # Success Response
        # -----------------------------

        return {

            "message":
            "PDF uploaded successfully",

            "filename":
            file.filename,

            "total_chunks":
            len(chunks)
        }

    except Exception as e:

        return {
            "error": str(e)
        }