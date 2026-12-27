#program using loops table
num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
# using While loop table
num = 7
i = 1
while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1
#do while loop table
num = 9
i = 1
while True:
    print(num, "x", i, "=", num * i)
    i += 1
    if i > 10:
        break