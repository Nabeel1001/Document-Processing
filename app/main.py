from fastapi import FastAPI, UploadFile, Form
from dotenv import load_dotenv
import os
import tempfile
import shutil

from app.utils.pdf_loader import extract_pages
from app.graph import build_graph

# Load environment variables
load_dotenv()

# Create FastAPI app (THIS WAS MISSING)
app = FastAPI()

# Build LangGraph
graph = build_graph()


@app.get("/")
def health_check():
    return {"status": "running"}


@app.post("/api/process")
async def process_claim(
    claim_id: str = Form(...),
    file: UploadFile = Form(...)
):
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        shutil.copyfileobj(file.file, tmp)
        path = tmp.name

    # Extract PDF pages
    pages = extract_pages(path)

    # Prepare state
    state = {
        "claim_id": claim_id,
        "pages": pages
    }

    # Run graph
    result = graph.invoke(state)

    return {
        "claim_id": claim_id,
        "data": result.get("result", {})
    }
