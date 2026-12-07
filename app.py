"""Medicine Reminder for Elders - main Streamlit app.
Run with:  streamlit run app.py
"""
from datetime import time

import streamlit as st
from streamlit_autorefresh import st_autorefresh

from config import REFRESH_SECONDS
from services import ai_service
from services.audio_service import text_to_speech
from services.reminder_service import (
    get_today_doses, mark_taken, now, today_key, urdu_reminder_text,
)
from services.storage import add_medicine, delete_medicine, load_data
from ui.styles import apply_styles

st.set_page_config(page_title="دوا یاد دہانی", page_icon="💊", layout="centered")
apply_styles()

# Re-run the page every N seconds so reminders appear on time
st_autorefresh(interval=REFRESH_SECONDS * 1000, key="clock_tick")

data = load_data()
if "announced" not in st.session_state:
    st.session_state.announced = set()

# ---------- Sidebar ----------
with st.sidebar:
    st.header("⚙️ Settings")
    audio_on = st.toggle("🔊 Urdu voice reminders", value=True)
    st.caption(
        "Tip: tap anywhere on the page once after opening the app, "
        "otherwise the browser may block automatic sound."
    )

st.title("💊 دوا یاد دہانی")
st.caption(f"Time now: {now().strftime('%I:%M %p')}  |  {today_key()}")

tab_today, tab_add, tab_ai = st.tabs(["📋 آج کی دوائیں", "➕ دوا شامل کریں", "🤖 مددگار"])

# ---------- Tab 1: Today ----------
with tab_today:
    doses = get_today_doses(data)
    due = [d for d in doses if d["status"] == "due"]

    if not data["medicines"]:
        st.info("ابھی کوئی دوا شامل نہیں۔ 'دوا شامل کریں' ٹیب میں جائیں۔")

    # Automatic voice alert (once per new due dose)
    new_due = [d for d in due if d["key"] not in st.session_state.announced]
    if due:
        st.error(f"⏰ {len(due)} دوا کا وقت ہو گیا ہے!")
    if new_due and audio_on:
        audio = text_to_speech(urdu_reminder_text(new_due))
        if audio:
            st.audio(audio, format="audio/mp3", autoplay=True)
        st.session_state.announced.update(d["key"] for d in new_due)

    for d in doses:
        med = d["med"]
        icon = {"due": "🔴 وقت ہو گیا", "taken": "✅ لے لی", "upcoming": "🕒 بعد میں"}[d["status"]]
        st.markdown(
            f"""<div class="card {d['status']}">
            <h3>{med['name']}</h3>
            ⏰ {d['time']} &nbsp;|&nbsp; مقدار: {med['dose'] or '-'} &nbsp;|&nbsp; {icon}
            </div>""",
            unsafe_allow_html=True,
        )
        if d["status"] == "due":
            c1, c2 = st.columns(2)
            if c1.button("✅ میں نے لے لی", key=f"take_{d['key']}"):
                mark_taken(data, d["key"])
                st.rerun()
            if c2.button("🔊 دوبارہ سنیں", key=f"play_{d['key']}"):
                audio = text_to_speech(urdu_reminder_text([d]))
                if audio:
                    st.audio(audio, format="audio/mp3", autoplay=True)

# ---------- Tab 2: Add medicine ----------
with tab_add:
    st.subheader("نئی دوا")
    times_per_day = st.selectbox("دن میں کتنی بار؟", [1, 2, 3, 4], index=1)
    defaults = [time(8, 0), time(14, 0), time(20, 0), time(22, 0)]

    with st.form("add_form", clear_on_submit=True):
        name = st.text_input("دوا کا نام (Medicine name)")
        dose = st.text_input("مقدار (e.g. 1 گولی / 5ml)")
        chosen_times = [
            st.time_input(f"وقت {i + 1}", value=defaults[i], key=f"t{i}")
            for i in range(times_per_day)
        ]
        notes = st.text_area("نوٹس (e.g. کھانے کے بعد)")
        submitted = st.form_submit_button("💾 محفوظ کریں")

    if submitted:
        if not name.strip():
            st.warning("دوا کا نام لکھیں۔")
        else:
            add_medicine(data, name, dose, [t.strftime("%H:%M") for t in chosen_times], notes)
            st.success("دوا محفوظ ہو گئی ✅")
            st.rerun()

    st.divider()
    st.subheader("میری دوائیں")
    for med in data["medicines"]:
        col1, col2 = st.columns([4, 1])
        col1.write(f"**{med['name']}** — {med['dose']} — {', '.join(med['times'])}")
        if col2.button("🗑️", key=f"del_{med['id']}"):
            delete_medicine(data, med["id"])
            st.rerun()

# ---------- Tab 3: AI helper ----------
with tab_ai:
    st.subheader("دوا کے بارے میں پوچھیں")
    st.caption("AI ڈاکٹر کا متبادل نہیں ہے۔ کسی بھی شک پر ڈاکٹر سے پوچھیں۔")

    if data["medicines"]:
        names = [m["name"] for m in data["medicines"]]
        pick = st.selectbox("اپنی دوا چنیں", names)
        if st.button("ℹ️ یہ دوا کس لیے ہے؟"):
            med = next(m for m in data["medicines"] if m["name"] == pick)
            with st.spinner("سوچ رہا ہوں..."):
                st.session_state.ai_answer = ai_service.explain_medicine(
                    med["name"], med["dose"], med["notes"]
                )

    question = st.text_input("یا اپنا سوال لکھیں")
    if st.button("❓ پوچھیں") and question.strip():
        with st.spinner("سوچ رہا ہوں..."):
            st.session_state.ai_answer = ai_service.answer_question(question)

    answer = st.session_state.get("ai_answer")
    if answer:
        st.markdown(f'<div class="urdu">{answer}</div>', unsafe_allow_html=True)
        if st.button("🔊 جواب سنیں"):
            audio = text_to_speech(answer)
            if audio:
                st.audio(audio, format="audio/mp3", autoplay=True)
            else:
                st.warning("آواز نہیں بن سکی۔")
