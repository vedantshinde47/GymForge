import sys

def log_workout():
    print("Logging...")
    return

def view_history():
    print("History...")  
    return

def main():

    if len(sys.argv) > 2:
        print("Invalid number of arguments.")
        return

    if len(sys.argv) == 2:
        flag = sys.argv[1].lower()

        if flag == "--h":
            print("GymForge logs your workouts and shows your workout history.")
        elif flag == "--u":
            print("Usage:")
            print("python project.py        start the menu")
            print("python project.py --h    show help")
            print("python project.py --u    show usage")
        else:
            print("Invalid flag: use --h or --u.")
        return
    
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