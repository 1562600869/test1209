import json
import os
from pathlib import Path


def get_data_file():
    env_path = os.environ.get("CRUISE_DATA_FILE")
    if env_path:
        return env_path
    return os.path.join(str(Path.home()), ".cruise_mgmt.json")


DATA_FILE = get_data_file()


def load_data():
    data_file = get_data_file()
    if not os.path.exists(data_file):
        return {
            "crews": [],
            "schedules": [],
            "trips": []
        }
    try:
        with open(data_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        if "crews" not in data:
            data["crews"] = []
        if "schedules" not in data:
            data["schedules"] = []
        if "trips" not in data:
            data["trips"] = []
        return data
    except (json.JSONDecodeError, IOError):
        return {
            "crews": [],
            "schedules": [],
            "trips": []
        }


def save_data(data):
    data_file = get_data_file()
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
