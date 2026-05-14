from fastapi import FastAPI

from app.api.routes.health import (
    router as health_router
)

from app.api.routes.upload import (
    router as upload_router
)

from app.api.routes.query import (
    router as query_router
)


app = FastAPI(
    title="Production RAG System",
    version="1.0.0"
)


@app.get("/")

def home():

    return {
        "message": "RAG Backend Running"
    }


app.include_router(health_router)

app.include_router(upload_router)

app.include_router(query_router)