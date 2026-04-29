from pycript import display

def update_attendance(day, absences):
    attendance_data = {
        "Monday": 0,
        "Tuesday": 0,
        "Wednesday": 0,
        "Thursday": 0,
        "Friday": 0
    }
    if day in attendance_data and absences.isdigit():
        attendance_data[day] = int(absences)
        return f"Updated {day} with {absences} absences."
    return "Invalid input."

def main():
    day = input("Enter the day: ")
    absences = input("Enter the number of absences: ")
    result = update_attendance(day, absences)
    display(result)

if __name__ == "__main__":
    main()