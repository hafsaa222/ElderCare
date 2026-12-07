"""Text -> Urdu speech using gTTS (free, needs internet)."""
from io import BytesIO

import streamlit as st
from gtts import gTTS

from config import TTS_LANGUAGE


@st.cache_data(show_spinner=False)
def text_to_speech(text: str) -> bytes | None:
    """Return MP3 bytes for the given text. Cached so the same text is not re-generated."""
    if not text.strip():
        return None
    try:
        buffer = BytesIO()
        gTTS(text=text, lang=TTS_LANGUAGE).write_to_fp(buffer)
        return buffer.getvalue()
    except Exception:
        return None
