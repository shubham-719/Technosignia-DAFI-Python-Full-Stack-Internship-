#Print multiplication tables.
num = int(input("Enter a number you want to print multiplication table for: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)