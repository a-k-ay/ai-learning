print("1. starting", flush=True)

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

print("2. sending request", flush=True)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="In one sentence, what does a recruiter look for in a resume?",
)

print("3. got reply", flush=True)
print(interaction.output_text)