#Reverse a number.
num = int(input("Enter a number you want to reverse: "))
reverse = 0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10
print("The reverse of the number is:", reverse)