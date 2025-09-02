"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""

import datetime

attendance = {}
student_id = 1

def start():
    while True:
        print("""
            1. Register
            2. Mark Present
            3. Mark Absent
            4. Get Report
        """)
        choice = int(input("Enter a choice: "))
        start_functions(choice)

def start_functions(choice):
    if choice == 1:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student name: ").strip().lower()
        register_student(student_id, name)

        
def register_student(student_id, name):
    """Register a student in the system."""
    if student_id in attendance:
        print("Student already exists.") 
    else:
        attendance[student_id] = {
            "name" : name,
        }
        print(f"Student registered with ID {student_id}: {name}")
        print("Current attendance list:", attendance)
    

def mark_present(student_ids):
    """Mark multiple students as present for today."""
    today = str(datetime.date.today())
    # implement logic
    pass

def mark_absent(student_ids):
    """Mark multiple students as absent for today."""
    today = str(datetime.date.today())
    #implement logic
    pass

def get_report(**kwargs):
    """Generate attendance report with optional filters."""
    report = {}
    # implement logic

    return report

start()