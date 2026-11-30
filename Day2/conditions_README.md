# Python Conditional Statements

## Objective
To check whether a number is positive, negative, or zero using conditional statements.

## Logic
1. Accept a number from the user.
2. Check whether the number is greater than zero.
3. If true, print Positive.
4. Otherwise, check whether it is less than zero.
5. If neither condition is true, print Zero.

## Concepts Used
- input()
- int()
- if
- elif
- else

## Example

```python
num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")
```

## Example Input

```text
Enter a number: -5
```

## Output

```text
Negative Number
```

## Conclusion
This program demonstrates decision-making using if, elif, and else statements.
