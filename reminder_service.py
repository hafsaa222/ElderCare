"""Works out which doses are taken, due now, or coming later today."""
from datetime import datetime

from config import TIMEZONE
from services.storage import save_data


def now() -> datetime:
    return datetime.now(TIMEZONE)


def today_key() -> str:
    return now().strftime("%Y-%m-%d")


def get_today_doses(data: dict) -> list:
    """Return every dose for today with a status: taken / due / upcoming."""
    current = now().strftime("%H:%M")
    taken_keys = set(data["log"].get(today_key(), []))
    doses = []
    for med in data["medicines"]:
        for t in med["times"]:
            key = f"{med['id']}|{t}"
            if key in taken_keys:
                status = "taken"
            elif t <= current:
                status = "due"
            else:
                status = "upcoming"
            doses.append({"key": key, "med": med, "time": t, "status": status})
    return sorted(doses, key=lambda d: d["time"])


def mark_taken(data: dict, dose_key: str) -> None:
    data["log"].setdefault(today_key(), [])
    if dose_key not in data["log"][today_key()]:
        data["log"][today_key()].append(dose_key)
    save_data(data)


def urdu_reminder_text(due_doses: list) -> str:
    """Build the spoken Urdu reminder (no AI needed, so it is fast and reliable)."""
    parts = ["دوا کا وقت ہو گیا ہے۔"]
    for d in due_doses:
        med = d["med"]
        line = f"{med['name']}"
        if med["dose"]:
            line += f"، مقدار {med['dose']}"
        parts.append(line + "۔")
    parts.append("براہ مہربانی دوا لے لیں۔")
    return " ".join(parts)
