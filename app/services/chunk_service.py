from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


class ChunkService:

    @staticmethod
    def split_documents(
        documents
    ):

        splitter = RecursiveCharacterTextSplitter(

            chunk_size=1500,

            chunk_overlap=300,

            separators=[
                "\n\n",
                "\n",
                " ",
                ""
            ]
        )

        chunks = splitter.split_documents(
            documents
        )

        return chunks