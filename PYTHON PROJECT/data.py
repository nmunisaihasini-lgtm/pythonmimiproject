import json
import os
from datetime import date, timedelta

FILE_NAME = "railway_data.json"


def create_sample_data():
    today = date.today()

    return [
        {
            "train": f"Express {101 + i}",
            "journey_date": (today + timedelta(days=i - 4)).isoformat(),
            "chart_date": (today + timedelta(days=i - 5)).isoformat()
        }
        for i in range(10)
    ]


def load_data():
    if not os.path.exists(FILE_NAME):
        save_data(create_sample_data())

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_data(journeys):
    with open(FILE_NAME, "w") as file:
        json.dump(journeys, file, indent=4)