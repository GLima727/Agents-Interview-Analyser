import os

from dotenv import load_dotenv
from groq import AsyncGroq, Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
async_client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")
TEMPERATURE = float(os.getenv("GROQ_TEMPERATURE", "0.2"))
