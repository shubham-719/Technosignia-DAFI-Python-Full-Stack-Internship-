# Factorial of a Number

## Objective
To calculate the factorial of a given number using Python.

## Logic
1. Accept a number from the user.
2. Initialize the factorial variable to 1.
3. Use a loop from 1 to the given number.
4. Multiply the factorial by each number in the loop.
5. Display the final result.

## Concepts Used
- input()
- int()
- for loop
- Multiplication

## Example

```python
num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial:", fact)
```

## Example Input

```text
Enter a number: 5
```

## Output

```text
Factorial: 120
```

## Conclusion
This program demonstrates how loops and multiplication can be used to calculate the factorial of a number.
