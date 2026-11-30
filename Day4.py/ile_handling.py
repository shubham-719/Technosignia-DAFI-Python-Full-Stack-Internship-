# Read and write data using files

filename = "students.txt"

# Write student records to file
with open(filename, "w") as file:
    file.write("101, Rahul, 85\n")
    file.write("102, Amit, 90\n")
    file.write("103, Sneha, 78\n")

print("Student records saved successfully!")

# Read student records from file
print("\n===== Student Records =====")

with open(filename, "r") as file:
    data = file.readlines()

    for record in data:
        print(record.strip())

# Append a new student record
with open(filename, "a") as file:
    file.write("104, Priya, 95\n")

print("\nNew student record added!")

# Read updated records
print("\n===== Updated Student Records =====")

with open(filename, "r") as file:
    for record in file:
        print(record.strip())