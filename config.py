"""All settings in one place. Change values here, not inside other files."""
import os
from zoneinfo import ZoneInfo

import streamlit as st

MODEL_NAME = "openai/gpt-oss-120b"       # Groq model
TIMEZONE = ZoneInfo("Asia/Karachi")      # Pakistan time
DATA_FILE = "data/medicines.json"        # where medicines are saved
REFRESH_SECONDS = 30                     # how often the app checks the time
TTS_LANGUAGE = "ur"                      # Urdu voice


def get_api_key() -> str:
    """Read the Groq key from Streamlit secrets or an environment variable."""
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return os.getenv("GROQ_API_KEY", "")
