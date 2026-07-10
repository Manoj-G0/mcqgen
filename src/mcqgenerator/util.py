import os
from dotenv import load_dotenv
load_dotenv()

HF_TOKEN = os.getenv("HUGGINGFACEHUB_API_KEY")

if HF_TOKEN is None:
    raise ValueError(
        "HUGGINGFACEHUB_API_TOKEN not found in environment variables."
    )