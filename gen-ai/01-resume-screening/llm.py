import time

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

MODELS = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]
TRIES_PER_MODEL = 2
RETRY_STATUSES = {429, 500, 503}


def ask_llm(prompt, schema):
    for model in MODELS:
        for attempt in range(TRIES_PER_MODEL):
            try:
                interaction = client.interactions.create(
                    model=model,
                    input=prompt,
                    response_format={
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": schema.model_json_schema(),
                    },
                )
                return schema.model_validate_json(interaction.output_text)
            except Exception as error:
                if getattr(error, "status_code", None) not in RETRY_STATUSES:
                    raise
                print(f"{model} failed with {error.status_code}, trying again...")
                time.sleep(5)

    raise RuntimeError("Gemini is busy. Please try again in a few minutes.")