# Prime Number Check

## Objective
To check whether a given number is prime or not.

## Logic
1. Accept a number from the user.
2. Check if the number is less than 2.
3. If it is less than 2, it is not prime.
4. Otherwise, check whether the number is divisible by any number from 2 up to its square root.
5. If a divisor is found, it is not prime.
6. If no divisor is found, it is prime.

## Concepts Used
- input()
- int()
- for loop
- if-else
- Modulo operator (%)

## Example

```python
num = int(input("Enter a number: "))

if num < 2:
    print("Not Prime")
else:
    is_prime = True

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime Number")
    else:
        print("Not Prime")
```

## Example Input

```text
Enter a number: 7
```

## Output

```text
Prime Number
```

## Conclusion
This program demonstrates the use of loops, conditional statements, and modulo operations to check prime numbers.
