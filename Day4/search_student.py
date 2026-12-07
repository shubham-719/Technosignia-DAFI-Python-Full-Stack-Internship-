# Student records
students = [
    {"id": 101, "name": "Rahul", "marks": 85},
    {"id": 102, "name": "Amit", "marks": 90},
    {"id": 103, "name": "Sneha", "marks": 78},
    {"id": 104, "name": "Priya", "marks": 95}
]

search = input("Enter Student ID or Name: ").strip()

found = False

for student in students:
    if search.lower() == student["name"].lower() or search == str(student["id"]):
        print("\nStudent Record Found!")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        found = True
        break

if not found:
    print("Student record not found.")