def log_workout():
    print("Logging...")  # placeholder for now
    return

def view_history():
    print("History...")  # placeholder for now
    return

def main():
    while True:

        print("\n----Welcome to GymForge----\n")
        print("1. Log Workouts: ")
        print("2. Show History:")
        print("3. Exit.")
        print()
        try:
            value = int(input("Enter your choice: "))

        except ValueError:
            print("Enter proper choice in integers only.")
            continue


        if value == 1:
            log_workout()
        elif value == 2:
            view_history()
        elif value == 3:
            print("Thank you for using GymForge!")
            return
        else:
            print("Invalid choice entered! Please enter again.")


if __name__ == "__main__":
    main()
