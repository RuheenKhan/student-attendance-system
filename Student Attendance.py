"""
main function - show Student Attendance Manager
print choice (Add student, Mark Attendance, View all students, Attendance report, Search student, Exit)
Take input from user
"""

student_data = []

#Function to add student
def add_student():
    print("\n----------Add Student----------")
    name = input("Enter student name: ").strip().title()
    student = {
        "name": name,
        "Attendance": "Not Marked",
    }
    student_data.append(student)
    print("Student Added Successfully!")

#Function to mark Attendance
def mark_attendance():
    if len(student_data)==0:
        print("No Student data found.")
        return

    name = input("Enter Student name: ").strip().title()
    found = False

    for student in student_data:
        if name == student["name"]:
            while True:
                attendance = input("Enter Attendance: P/A ").upper()
                if attendance == "P":
                    student["Attendance"]="Present"
                    break
                elif attendance == "A":
                    student["Attendance"]="Absent"
                    break
                else:
                    print("Invalid input! Please enter P/A")
            found = True
            print("Attendance updated successfully.")
            break
    if not found:
        print("Student not found.")

#function to view attendance
def view_student():
    if len(student_data)==0:
        print("No Student Data Found.")
        return

    print("\n--------------------------------")
    print(f"{'S.Name':20}{'Attendance'}")
    print("--------------------------------")
    for student in student_data:
        print(f"{student['name']:20}{student['Attendance']} ")

#Function to view all student report
def attendance_report():
    if len(student_data)==0:
        print("No Student data found")
        return

    present = 0
    absent = 0
    not_marked = 0

    for student in student_data:
        if student['Attendance'] == "Present":
            present+=1
        elif student['Attendance'] == "Absent":
            absent+=1
        else:
            not_marked+=1

    print("\n---------Attendance Report----------")
    print(f"Total Student : {len(student_data)}")
    print(f"Present       : {present}")
    print(f"Absent        : {absent}")
    print(f"Not Marked    : {not_marked}")

#function to search student
def search_student():
    if len(student_data) == 0:
        print("No student data found")
        return

    name = input("Enter Student name: ").strip().title()
    found = False

    for student in student_data:
        if student['name']== name:
            print("\nStudent Found")
            print("---------------------------")
            print(f"Student name       : {student['name']}")
            print(f"Student Attendance : {student['Attendance']}")
            found = True
            break
    if not found:
        print("No student found.")

while True:
    print("\n")
    print("="*30)
    print("Student Attendance Manager")
    print("="*30)

    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. View all students")
    print("4. Attendance report")
    print("5. Search student")
    print("6. Exit")

    choice = input("\nEnter Your Choice! ")


    if choice=="1":
        add_student()
    elif choice=="2":
        mark_attendance()
    elif choice=="3":
        view_student()
    elif choice=="4":
        attendance_report()
    elif choice=="5":
        search_student()
    elif choice=="6":
        print("Thank You!")
        print("Good to See You!")
        break
    else:
        print("Invalid Choice...\n Try Again!")