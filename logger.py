from validators import validate_exercise, validate_weight, validate_count
from storage import save_workout, load_workouts

def log_workout():
    try:
        exercise = validate_exercise(input("Exercise: "))
        
        weight = validate_weight(input("Weight: "))
        
        sets = validate_count(input("Sets: "))
        
        reps = validate_count(input("Reps: "))

    except ValueError as e:
        print("Error:", e)
        return  

    print(f"{sets} x {reps} {exercise} @ {weight} Kg")
    save_workout(exercise, weight, sets, reps)
    print("Workout saved.")

def view_history():
    workouts = load_workouts()

    if not workouts:
        print("No workouts logged yet.")
        return

    for row in workouts:
        print(f"{row['date']} | {row['exercise']} | {row['sets']} x {row['reps']} @ {row['weight']} kg")