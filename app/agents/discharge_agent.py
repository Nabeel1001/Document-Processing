from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    response_format={"type": "json_object"}
)


def extract_discharge(pages):

    if not pages:
        return {}

    text = "\n".join(p["text"] for p in pages)

    prompt = f"""
Extract discharge summary.

Return JSON:

{{
  "diagnosis": string,
  "admit_date": string,
  "discharge_date": string,
  "physician": string,
  "hospital": string
}}

Text:
{text}
"""

    res = llm.invoke(prompt).content

    return res
