# Store and process student records

students = []

# Add student records
students.append({"id": 101, "name": "Rahul", "marks": 85})
students.append({"id": 102, "name": "Amit", "marks": 90})
students.append({"id": 103, "name": "Sneha", "marks": 78})
students.append({"id": 104, "name": "Priya", "marks": 95})

# Display all records
print("===== Student Records =====")

for student in students:
    print("ID:", student["id"])
    print("Name:", student["name"])
    print("Marks:", student["marks"])
    print("--------------------")

# Calculate average marks
total_marks = 0

for student in students:
    total_marks += student["marks"]

average = total_marks / len(students)

print("Average Marks:", average)

# Find student with highest marks
top_student = students[0]

for student in students:
    if student["marks"] > top_student["marks"]:
        top_student = student

print("\n===== Top Student =====")
print("Name:", top_student["name"])
print("Marks:", top_student["marks"])