import os
import datetime
from datetime import timedelta
import json
today = datetime.now().date()

try:
    with open("streak.json") as f:
        data = json.load(f)
except FileNotFoundError:
    data = {
        "last day":None,
        "streak":0
    }

last_day = data["last day"]
if today == last_day:
    print("Already coded today")
elif today == last_day + timedelta(days=1):
    streak = data["streak"]
    data = {
        "last day": last_day,
        "streak": streak + 1
    }

    with open("streak.json", "w") as f:
        json.dump(data, f)

    print(f"Streak continued 🔥. Now at a{data['streak']} streak.")
else:
    with open("streak.json", "w") as f:
        data = {
            "last day": last_day,
            "streak": 0
        }

    print("Streak lost 💀")
