from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = "gpt-4o-mini"
ASSISTANT_NAME = "Jarvis"
USER_NAME = "João Victor"