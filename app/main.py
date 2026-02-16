# Load env before anything else
from app.config import *  # noqa

import os
import tempfile
import shutil

from fastapi import FastAPI, UploadFile, Form, File


from app.utils.pdf_loader import extract_pages
from app.graph import build_graph

# Create FastAPI app
app = FastAPI(title="Claim Processing API")

# Build LangGraph once
graph = build_graph()


@app.get("/")
def health_check():
    return {"status": "running"}


@app.post("/api/process")
async def process_claim(
    claim_id: str = Form(...),
    file: UploadFile = File(...)

):
    """
    Process insurance claim PDF and extract data
    """

    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        shutil.copyfileobj(file.file, tmp)
        pdf_path = tmp.name

    try:
        # Extract pages
        pages = extract_pages(pdf_path)

        # Run LangGraph pipeline
        state = {
            "claim_id": claim_id,
            "pages": pages
        }


        result = graph.invoke(state)

        return {
            "claim_id": claim_id,
            "status": "success",
            "data": result.get("result", {})
        }

    except Exception as e:

        return {
            "claim_id": claim_id,
            "status": "error",
            "message": str(e)
        }

    finally:
        
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
