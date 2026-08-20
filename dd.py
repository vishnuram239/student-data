# STUDENT MANAGEMENT SYSTEM

students = []
def add_student():
    print("\n--- Add Student ---")
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = int(input("Enter marks: "))

    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!\n")


# Function to display all students
def display_students():
    print("\n--- Student List ---")

    if len(students) == 0:
        print("No students found.\n")
        return

    for s in students:
        print(f"Name: {s['name']}, Roll: {s['roll']}, Marks: {s['marks']}")
    print()


# Function to search student
def search_student():
    print("\n--- Search Student ---")
    roll = input("Enter roll number: ")

    for s in students:
        if s['roll'] == roll:
            print(f"Found -> Name: {s['name']}, Marks: {s['marks']}\n")
            return

    print("Student not found.\n")


# Function to calculate grade
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"


# Function to show grades
def show_grades():
    print("\n--- Student Grades ---")

    if len(students) == 0:
        print("No data available.\n")
        return

    for s in students:
        grade = calculate_grade(s['marks'])
        print(f"{s['name']} (Roll: {s['roll']}) -> Grade: {grade}")
    print()


# Function to delete student
def delete_student():
    print("\n--- Delete Student ---")
    roll = input("Enter roll number: ")

    for s in students:
        if s['roll'] == roll:
            students.remove(s)
            print("Student deleted successfully!\n")
            return

    print("Student not found.\n")


# Function to update student
def update_student():
    print("\n--- Update Student ---")
    roll = input("Enter roll number: ")

    for s in students:
        if s['roll'] == roll:
            new_marks = int(input("Enter new marks: "))
            s['marks'] = new_marks
            print("Marks updated successfully!\n")
            return

    print("Student not found.\n")


# Main menu function
def menu():
    while True:
        print("====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Show Grades")
        print("5. Update Marks")
        print("6. Delete Student")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            display_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            show_grades()
        elif choice == '5':
            update_student()
        elif choice == '6':
            delete_student()
        elif choice == '7':
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.\n")


# Run the program
menu()