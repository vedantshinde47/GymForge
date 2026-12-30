from validators import validate_exercise, validate_weight, validate_count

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


def view_history():
    print("History...")  
    return