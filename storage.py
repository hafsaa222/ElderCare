"""Saving and loading medicines (simple JSON file)."""
import json
import os
import uuid

from config import DATA_FILE


def load_data() -> dict:
    if not os.path.exists(DATA_FILE):
        return {"medicines": [], "log": {}}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {"medicines": [], "log": {}}


def save_data(data: dict) -> None:
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add_medicine(data: dict, name: str, dose: str, times: list, notes: str) -> None:
    data["medicines"].append(
        {
            "id": uuid.uuid4().hex[:8],
            "name": name.strip(),
            "dose": dose.strip(),
            "times": sorted(set(times)),
            "notes": notes.strip(),
        }
    )
    save_data(data)


def delete_medicine(data: dict, med_id: str) -> None:
    data["medicines"] = [m for m in data["medicines"] if m["id"] != med_id]
    save_data(data)
