// Demonstrates for, while, and do-while loops
function multiplicationTable(n) {
  console.log(`--- Multiplication Table of ${n} ---`);
  for (let i = 1; i <= 10; i++) {
    console.log(`${n} x ${i} = ${n * i}`);
  }
}

function factorial(n) {
  let result = 1;
  let i = n;
  while (i > 1) {
    result *= i;
    i--;
  }
  return result;
}

function sumEvenUpTo(limit) {
  let sum = 0;
  let current = 2;
  do {
    if (current <= limit) sum += current;
    current += 2;
  } while (current <= limit);
  return sum;
}

multiplicationTable(6);
console.log("Factorial of 6:", factorial(6));
console.log("Sum of even numbers up to 20:", sumEvenUpTo(20));
