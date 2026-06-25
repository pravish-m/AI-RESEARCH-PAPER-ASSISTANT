import os
from dotenv import load_dotenv


# Load environment variables
load_dotenv()


# Get Gemini API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


# Gemini Model Settings
MODEL_NAME = "gemini-2.0-flash"

TEMPERATURE = 0.3