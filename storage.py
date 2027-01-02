import csv 
import os
from datetime import datetime

FILE = "workouts.csv"
FIELDS = ["date", "exercise", "weight", "sets", "reps"]

def save_workout(exercise, weight, sets, reps):
    file_exists = os.path.exists(FILE)

    with open(FILE, "a", newline="") as f:
        writer = csv.DictWriter(f,fieldnames=FIELDS)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
    "date": datetime.now().strftime("%Y-%m-%d"),
    "exercise": exercise,
    "weight" : weight,
    "sets": sets,
    "reps": reps
})

def load_workouts():
    
    try: 
        with open(FILE, "r", newline="") as f:
            return list(csv.DictReader(f))


    except FileNotFoundError:
        return []