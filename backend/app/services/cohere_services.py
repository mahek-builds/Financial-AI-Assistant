import os
from pathlib import Path

import cohere
from dotenv import load_dotenv

from app.PROMPT.prompt import SYSTEM_PROMPT

load_dotenv()

api_key = os.getenv("COHERE_API_KEY")
model_name = "command-a-plus-05-2026"

if not api_key:
    raise RuntimeError("COHERE_API_KEY is not configured")

client = cohere.ClientV2(api_key=api_key)
DATA_PATH = Path(__file__).resolve().parents[3] / "data" / "raw" / "filling 10-k.csv"



def stream_chat(message: str):
    financial_context = DATA_PATH.read_text(encoding="utf-8-sig")
    response = client.chat_stream(
        model=model_name,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    f"Verified financial data from the raw 10-K CSV:\n{financial_context}\n\n"
                    f"Question: {message}"
                ),
            },
        ],
    )

    for event in response:
        if event.type == "content-delta":
            text = event.delta.message.content.text
            if text is not None:
                yield text

