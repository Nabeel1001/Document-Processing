from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    response_format={"type": "json_object"}
)


def extract_identity(pages):

    if not pages:
        return {}

    text = "\n".join(p["text"] for p in pages)

    prompt = f"""
Extract patient identity information.

Return JSON with this schema:

{{
  "name": string,
  "dob": string,
  "id_number": string,
  "policy_number": string
}}

Text:
{text}
"""

    res = llm.invoke(prompt).content

    return res
