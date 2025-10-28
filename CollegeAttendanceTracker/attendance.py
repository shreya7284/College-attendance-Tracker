import csv
from datetime import datetime

STUDENTS_FILE = 'students.csv'
ATTENDANCE_FILE = 'attendance.csv'

# ---------------------------
# Step 1: Load Students
# ---------------------------
def load_students():
    students = []
    with open(STUDENTS_FILE, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
    return students


# ---------------------------
# Step 2: Mark Attendance
# ---------------------------
def mark_attendance(students):
    date = datetime.now().strftime('%Y-%m-%d')
    print(f"\nMarking attendance for date: {date}")
    attendance_data = []

    for student in students:
        while True:
            status = input(f"Is {student['student_name']} present? (P/A): ").strip().upper()
            if status in ['P', 'A']:
                attendance_data.append({
                    'date': date,
                    'student_id': student['student_id'],
                    'status': status
                })
                break
            else:
                print("❌ Invalid input. Enter 'P' for present or 'A' for absent.")

    save_attendance(attendance_data)
    print("\n✅ Attendance saved successfully!")


# ---------------------------
# Step 3: Save Attendance
# ---------------------------
def save_attendance(attendance_data):
    file_exists = False
    try:
        open(ATTENDANCE_FILE, 'r').close()
        file_exists = True
    except FileNotFoundError:
        pass

    with open(ATTENDANCE_FILE, 'a', newline='') as file:
        fieldnames = ['date', 'student_id', 'status']
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerows(attendance_data)


# ---------------------------
# Step 4: View Attendance
# ---------------------------
def view_attendance():
    try:
        with open(ATTENDANCE_FILE, 'r') as file:
            reader = csv.DictReader(file)
            print("\n📅 Attendance Records:")
            for row in reader:
                print(f"{row['date']} - Student ID {row['student_id']} - {row['status']}")
    except FileNotFoundError:
        print("⚠️ No attendance records found!")



# ---------------------------
# Step 5: Main Menu
# ---------------------------
def main():
    while True:
        print("\n=== College Attendance Tracker ===")
        print("1. Mark Attendance")
        print("2. View Attendance Records")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            students = load_students()
            mark_attendance(students)
        elif choice == '2':
            view_attendance()
        elif choice == '3':
             print("👋 Exiting... Goodbye!")
             break
        else:
            print("❌ Invalid choice, try again!")


if __name__ == "__main__":
    main()
