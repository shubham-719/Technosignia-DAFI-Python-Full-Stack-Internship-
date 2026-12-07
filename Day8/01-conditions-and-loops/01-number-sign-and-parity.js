// Demonstrates var, let, const, operators, and if/else conditionals
const testNumbers = [-12, 0, 7, 24];

function classifyNumber(num) {
  let sign;
  if (num > 0) {
    sign = "Positive";
  } else if (num < 0) {
    sign = "Negative";
  } else {
    sign = "Zero";
  }

  const parity = num % 2 === 0 ? "Even" : "Odd";
  return `${num} -> ${sign}, ${parity}`;
}

for (let i = 0; i < testNumbers.length; i++) {
  console.log(classifyNumber(testNumbers[i]));
}
