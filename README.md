# 💊 Medicine Reminder for Elders (Urdu + Voice)

## Folder structure
```
medicine_app/
├── app.py                  # main screen (run this)
├── config.py               # settings (model, timezone, refresh time)
├── requirements.txt
├── services/
│   ├── storage.py          # save/load medicines
│   ├── reminder_service.py # due / taken / upcoming logic
│   ├── audio_service.py    # Urdu text-to-speech (gTTS)
│   └── ai_service.py       # Groq openai/gpt-oss-120b
├── ui/styles.py            # big fonts, colours, Urdu font
└── .streamlit/secrets.toml.example
```

## Run on your computer
```
pip install -r requirements.txt
mkdir -p .streamlit && cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# edit secrets.toml and paste your Groq key (https://console.groq.com/keys)
streamlit run app.py
```

deployment

https://eldercare-forall.streamlit.app/#dwa-yad-dhany 
visit here 
## Deploy (Streamlit Community Cloud)
1. Upload this folder to a GitHub repo (secrets.toml is in .gitignore - good).
2. share.streamlit.io -> New app -> pick repo -> main file: app.py
3. Advanced settings -> Secrets -> paste: GROQ_API_KEY = "gsk_..."

## Important limits
- Reminders work while the app page is open (it checks every 30 seconds).
- Browsers need one tap on the page before sound can auto-play.
- Streamlit Cloud can erase data/medicines.json on restart. For real use, switch
  storage.py to a database (Supabase / Firebase / SQLite on a VPS).
- The AI gives general info only, not medical advice.
