"""
main function - show Student Attendance Manager
print choice (Add student, Mark Attendance, View all students, Attendance report, Search student, Exit)
Take input from user
"""

student_data = []
def add_student():
    print("----------Add Student----------")
    name = input("Enter student name: ")
    student = {
        "name": name,
        "Attendence": "Not Marked",
    }
    student_data.append(student)
    print("Student Added Successfully")

def mark_attendance():
    if student_data==0:
        print("No Student data found")
        return
    for student in student_data:
        name = input("Enter Student name: ")
        if name == student["name"]:
            attendance = input("Enter Attendance: P/A ")
            student["Attendence"] = attendance
        else:
            print("This Student name not found, Try Again!")

def view_student():
    if student_data==0:
        print("No Student Data Found")
        return
    for student in student_data:
        print(f"{student['name']}{student['Attendence']} ")

def attendance_report():
    print("Attendence Report")
    present = 0
    absent = 0
    not_marked = 0

    print(f"Total Student: {len(student_data)}")
    for student in student_data:
        if student['Attendence'] == "P":
            present+=1
        elif student['Attendence'] == "A":
            absent+=1
        elif student['Attendence'] == "Not Marked":
            not_marked+=1

    print(f"Present: {present}")
    print(f"Absent: {absent}")
    print(f"Not Marked: {not_marked}")

def search_student():
    if student_data == 0:
        print("No student data found")
        return

    name = input("Enter Student name.")
    for student in student_data:
        if student['name']== name:
            print(f"Student name: {student['name']} Student Attendance: {student['Attendence']}")
            break
        else:
            print("Invalid name! Try again.")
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