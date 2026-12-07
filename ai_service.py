"""Talks to Groq (openai/gpt-oss-120b) to explain medicines in simple Urdu."""
from groq import Groq

from config import MODEL_NAME, get_api_key

SYSTEM_PROMPT = """آپ بزرگوں کے لیے ایک مہربان اور صبر کرنے والے مددگار ہیں۔
قواعد:
1. ہمیشہ آسان، سادہ اردو میں جواب دیں۔ چھوٹے جملے استعمال کریں۔
2. جواب مختصر رکھیں (زیادہ سے زیادہ 6 جملے)۔
3. آپ ڈاکٹر نہیں ہیں۔ بیماری کی تشخیص نہ کریں اور دوا کی مقدار نہ بدلیں۔
4. اگر خطرے کی بات ہو (سانس کی تکلیف، سینے میں درد، شدید الرجی) تو فوراً ڈاکٹر یا ہسپتال جانے کو کہیں۔
5. آخر میں ایک جملہ لکھیں: "مزید معلومات کے لیے اپنے ڈاکٹر یا فارماسسٹ سے پوچھیں۔"
"""


def _ask(user_message: str) -> str:
    api_key = get_api_key()
    if not api_key:
        return "⚠️ Groq API key نہیں ملی۔ براہ کرم secrets میں GROQ_API_KEY شامل کریں۔"
    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message},
            ],
            temperature=0.4,
            max_completion_tokens=1024,
            reasoning_effort="low",
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"⚠️ معذرت، کچھ مسئلہ ہو گیا: {e}"


def explain_medicine(name: str, dose: str, notes: str) -> str:
    return _ask(
        f"دوا کا نام: {name}\nمقدار: {dose}\nنوٹس: {notes}\n"
        "یہ دوا عام طور پر کس لیے استعمال ہوتی ہے، اور اسے لینے میں کیا احتیاط کرنی چاہیے؟"
    )


def answer_question(question: str) -> str:
    return _ask(question)
