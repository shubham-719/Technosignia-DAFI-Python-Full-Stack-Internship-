# Student records
students = [
    {"id": 101, "name": "Rahul", "marks": 85},
    {"id": 102, "name": "Amit", "marks": 90},
    {"id": 103, "name": "Sneha", "marks": 78},
    {"id": 104, "name": "Priya", "marks": 95}
]

# Sort by name
students_by_name = sorted(students, key=lambda s: s["name"])

print("===== Students Sorted by Name =====")

for student in students_by_name:
    print(student["id"], student["name"], student["marks"])

# Sort by marks
students_by_marks = sorted(students, key=lambda s: s["marks"])

print("\n===== Students Sorted by Marks =====")

for student in students_by_marks:
    print(student["id"], student["name"], student["marks"])