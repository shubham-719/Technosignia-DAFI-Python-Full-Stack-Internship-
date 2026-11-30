# Student records using List and Dictionary

students = [
    {"id": 101, "name": "Rahul", "marks": 85},
    {"id": 102, "name": "Amit", "marks": 90},
    {"id": 103, "name": "Sneha", "marks": 78}
]

# Display all students
print("===== Student Records =====")

for student in students:
    print(student)

# Add a new student
new_student = {"id": 104, "name": "Priya", "marks": 95}
students.append(new_student)

print("\nAfter Adding Student:")
for student in students:
    print(student)

# Update student marks
students[0]["marks"] = 92

print("\nAfter Updating Marks:")
for student in students:
    print(student)

# Search student by ID
search_id = 102

for student in students:
    if student["id"] == search_id:
        print("\nStudent Found:")
        print(student)

# Delete student
students = [student for student in students if student["id"] != 103]

print("\nAfter Deleting Student:")
for student in students:
    print(student)

# Calculate total marks
total_marks = sum(student["marks"] for student in students)

print("\nTotal Marks:", total_marks)

# Calculate average marks
average = total_marks / len(students)

print("Average Marks:", average)
