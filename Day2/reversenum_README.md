# Reverse a Number

## Objective
To reverse the digits of a given number using Python.

## Logic
1. Accept a number from the user.
2. Initialize reverse to 0.
3. Extract the last digit using the modulo operator (%).
4. Multiply reverse by 10 and add the extracted digit.
5. Remove the last digit from the original number using integer division (//).
6. Repeat until the number becomes zero.
7. Display the reversed number.

## Concepts Used
- while loop
- Modulo operator (%)
- Integer division (//)
- Variables

## Example

```python
num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed Number:", reverse)
```

## Example Input

```text
Enter a number: 1234
```

## Output

```text
Reversed Number: 4321
```

## Conclusion
This program demonstrates how a while loop and arithmetic operators can be used to reverse a number.
