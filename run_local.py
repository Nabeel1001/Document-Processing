import os
from dotenv import load_dotenv

# LOAD ENV FIRST (IMPORTANT)
load_dotenv()

from app.utils.pdf_loader import extract_pages
from app.graph import build_graph


def main():

    pdf_path = "final.pdf"  

    print("Reading PDF...")
    pages = extract_pages(pdf_path)

    print(f"Total Pages: {len(pages)}")

    graph = build_graph()

    state = {
        "claim_id": "LOCAL_TEST_001",
        "pages": pages
    }



    print("Running LangGraph pipeline...\n")

    result = graph.invoke(state)

    print("\n===== FINAL OUTPUT =====\n")
    print(result.get("result"))

if __name__ == "__main__":
    main()
