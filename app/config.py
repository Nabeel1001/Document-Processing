import os
from dotenv import load_dotenv

# Load .env ASAP
load_dotenv()

# Fail fast if missing
if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("OPENAI_API_KEY not set")
