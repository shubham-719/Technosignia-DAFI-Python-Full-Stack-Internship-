#Build a simple Student Management Console Application using OOP concepts.
class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            raise ValueError("Marks must be between 0 and 100")


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self):
        try:
            roll_no = int(input("Enter Roll Number: "))
            name = input("Enter Student Name: ")
            marks = float(input("Enter Marks: "))

            if not 0 <= marks <= 100:
                print("Marks must be between 0 and 100.")
                return

            if any(s.roll_no == roll_no for s in self.students):
                print("Roll number already exists.")
                return

            student = Student(roll_no, name, marks)
            self.students.append(student)

            print("Student added successfully!")

        except ValueError:
            print("Invalid input!")

    def display_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            print("\nRoll Number:", student.roll_no)
            print("Name:", student.name)
            print("Marks:", student.get_marks())

    def search_student(self):
        try:
            roll_no = int(input("Enter Roll Number to search: "))

            for student in self.students:
                if student.roll_no == roll_no:
                    print("Name:", student.name)
                    print("Marks:", student.get_marks())
                    return

            print("Student not found.")

        except ValueError:
            print("Invalid Roll Number!")

    def delete_student(self):
        try:
            roll_no = int(input("Enter Roll Number to delete: "))

            for student in self.students:
                if student.roll_no == roll_no:
                    self.students.remove(student)
                    print("Student deleted successfully!")
                    return

            print("Student not found.")

        except ValueError:
            print("Invalid Roll Number!")

    def menu(self):
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. Display Students")
            print("3. Search Student")
            print("4. Delete Student")
            print("5. Exit")

            try:
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    self.add_student()

                elif choice == 2:
                    self.display_students()

                elif choice == 3:
                    self.search_student()

                elif choice == 4:
                    self.delete_student()

                elif choice == 5:
                    print("Exiting application...")
                    break

                else:
                    print("Invalid choice!")

            except ValueError:
                print("Please enter a valid number.")


# Main program
app = StudentManagement()
app.menu()