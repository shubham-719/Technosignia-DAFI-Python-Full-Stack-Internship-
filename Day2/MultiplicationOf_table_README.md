# Multiplication Table

## Objective
To print the multiplication table of a given number.

## Logic
1. Accept a number from the user.
2. Use a for loop from 1 to 10.
3. Multiply the given number by each loop value.
4. Display the multiplication result.

## Concepts Used
- input()
- int()
- for loop
- Multiplication operator (*)

## Example

```python
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
```

## Example Input

```text
Enter a number: 5
```

## Output

```text
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50
```

## Conclusion
This program demonstrates how a for loop is used to generate a multiplication table.
