import json
from langchain_openai import ChatOpenAI


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


DOC_TYPES = [
    "claim_forms",
    "cheque_or_bank_details",
    "identity_document",
    "itemized_bill",
    "discharge_summary",
    "prescription",
    "investigation_report",
    "cash_receipt",
    "other"
]


def classify_page(text: str):

    prompt = f"""
You are a medical document classifier.

Classify the following page into ONE of these types:

{DOC_TYPES}

Return ONLY valid JSON:

{{
  "type": "<one_type>"
}}

Page Text:
{text}
"""

    res = llm.invoke(prompt).content

    try:
        data = json.loads(res)
        return data["type"]
    except:
        return "other"


def segregate_pages(pages):

    classified = {t: [] for t in DOC_TYPES}

    for page in pages:

        doc_type = classify_page(page["text"])

        if doc_type not in classified:
            doc_type = "other"

        classified[doc_type].append(page)

    return classified
