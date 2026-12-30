def validate_exercise(text):
    if text.isdigit():
        raise ValueError("Exercise cannot be only numbers.")
    
    text = text.strip()
    if not text:
        raise ValueError("Exercise cannot be empty.")
    return text

def validate_weight(weight):
    weight = float(weight)
    if weight < 0 :
        raise ValueError("Weight cannot be less than zero.")
    return weight

def validate_count(count):
    count = int(count)
    if count <= 0:
        raise ValueError("Count must be greater than zero.")
    return count