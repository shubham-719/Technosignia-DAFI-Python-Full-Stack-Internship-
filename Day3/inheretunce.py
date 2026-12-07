class Person:
    def __init__(self, name):
        self.name = name

    def display_name(self):
        print("Name:", self.name)


class Student(Person):
    def __init__(self, name, roll_no, marks):
        super().__init__(name)
        self.roll_no = roll_no
        self.marks = marks

    def display_student(self):
        self.display_name()
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)


s1 = Student("Rahul", 101, 85)
s1.display_student()