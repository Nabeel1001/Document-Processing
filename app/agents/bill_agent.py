from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    response_format={"type": "json_object"}
)


def extract_bill(pages):

    if not pages:
        return {}

    text = "\n".join(p["text"] for p in pages)

    prompt = f"""
Extract itemized billing information.

Return JSON:

{{
  "items": [
    {{
      "name": string,
      "qty": string,
      "rate": string,
      "amount": string
    }}
  ],
  "subtotal": string,
  "tax": string,
  "total": string,
  "patient_responsibility": string
}}

Text:
{text}
"""

    res = llm.invoke(prompt).content

    return res
