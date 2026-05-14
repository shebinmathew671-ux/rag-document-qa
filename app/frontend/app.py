import streamlit as st
import requests


BACKEND_URL = "http://127.0.0.1:8000"


# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Production RAG System",
    layout="wide"
)


st.title("📘 Production RAG System")


# =====================================
# PDF UPLOAD SECTION
# =====================================

st.header("Upload PDF")


uploaded_files = st.file_uploader(
    "Choose PDF Files",
    type=["pdf"],
    accept_multiple_files=True
)


if uploaded_files:

    for uploaded_file in uploaded_files:

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/pdf"
            )
        }

        try:

            response = requests.post(
                f"{BACKEND_URL}/upload",
                files=files
            )

            result = response.json()

            # ---------------------------------
            # ERROR HANDLING
            # ---------------------------------

            if "error" in result:

                st.error(
                    result["error"]
                )

            else:

                st.success(
                    f"{uploaded_file.name} uploaded successfully"
                )

                st.write(
                    f"Total chunks: "
                    f"{result.get('total_chunks')}"
                )

        except Exception as e:

            st.error(
                f"Upload failed: {str(e)}"
            )


# =====================================
# QUESTION ANSWERING SECTION
# =====================================

st.header("Ask Questions")


question = st.text_input(
    "Enter your question"
)


if st.button("Ask"):

    if question.strip() == "":

        st.warning(
            "Please enter a question"
        )

    else:

        payload = {
            "question": question
        }

        try:

            response = requests.post(
                f"{BACKEND_URL}/ask",
                json=payload
            )

            result = response.json()

            # ---------------------------------
            # ERROR HANDLING
            # ---------------------------------

            if "error" in result:

                st.error(
                    result["error"]
                )

            else:

                st.subheader("Answer")

                st.write(
                    result.get("answer")
                )

                st.subheader("Sources")

                sources = result.get(
                    "sources",
                    []
                )

                if len(sources) == 0:

                    st.warning(
                        "No sources retrieved"
                    )

                else:

                    for i, source in enumerate(
                        sources
                    ):

                        st.write(
                            f"Source {i+1}:"
                        )

                        st.info(source)

        except Exception as e:

            st.error(
                f"Request failed: {str(e)}"
            )