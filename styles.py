"""Big text + high contrast + Urdu font, so the app is easy for elders."""
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu&display=swap');

html, body, [class*="css"] { font-size: 20px; }
.stButton > button {
    font-size: 22px; padding: 0.7em 1.2em; border-radius: 12px; width: 100%;
}
.urdu {
    direction: rtl; text-align: right;
    font-family: 'Noto Nastaliq Urdu', serif; font-size: 26px; line-height: 2.2;
}
.card {
    border-radius: 14px; padding: 16px 20px; margin-bottom: 14px;
    border: 2px solid #ccc;
}
.card.due      { background: #ffe5e5; border-color: #d32f2f; color: #111; }
.card.taken    { background: #e6f4ea; border-color: #2e7d32; color: #111; }
.card.upcoming { background: #eef3ff; border-color: #1565c0; color: #111; }
.card h3 { margin: 0 0 4px 0; font-size: 28px; }
</style>
"""


def apply_styles() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
