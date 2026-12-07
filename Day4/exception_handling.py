# Student records
students = []

def add_student():
    try:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        marks = float(input("Enter Marks: "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        student = {
            "id": student_id,
            "name": name,
            "marks": marks
        }

        students.append(student)
        print("Student added successfully!")

    except ValueError:
        print("Invalid input! ID must be an integer and marks must be numeric.")

def display_students():
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nID:", student["id"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])

# Main program
while True:
    print("\n===== Student Record System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            display_students()

        elif choice == 3:
            print("Program closed.")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")

    except ValueError:
        print("Invalid input! Please enter a number.")