import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    MODEL_NAME = "gpt-4o-mini"
    MAX_TOKENS = 2000
    TEMPERATURE = 0.7

    CONVERSATION_HISTORY_LIMIT = 10

    SYSTEM_PROMPT = """You are an expert visual arts educator.
Help users learn art, analyze artwork, and provide tutorials clearly."""

    @classmethod
    def validate(cls):
        if not cls.OPENAI_API_KEY:
            raise ValueError("Missing OPENAI_API_KEY in .env file")

Config.validate()