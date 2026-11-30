# Largest of Three Numbers

## Objective
To find the largest number among three given numbers.

## Logic
1. Accept three numbers from the user.
2. Compare the first number with the second and third numbers.
3. If the first number is greater, it is the largest.
4. Otherwise, compare the second number with the third number.
5. Display the largest number.

## Concepts Used
- input()
- int()
- Comparison operators
- if-else

## Example

```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)
```

## Example Input

```text
Enter first number: 10
Enter second number: 25
Enter third number: 15
```

## Output

```text
Largest: 25
```

## Conclusion
This program demonstrates comparison operators and conditional statements to find the largest number.
