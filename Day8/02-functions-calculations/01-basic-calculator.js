// Functions for basic arithmetic and percentage calculations
function add(a, b) {
  return a + b;
}

function subtract(a, b) {
  return a - b;
}

function multiply(a, b) {
  return a * b;
}

function divide(a, b) {
  if (b === 0) return "Error: Division by zero";
  return a / b;
}

function calculatePercentage(obtained, total) {
  if (total <= 0) return 0;
  return Number(((obtained / total) * 100).toFixed(2));
}

console.log("Add:", add(25, 15));
console.log("Subtract:", subtract(25, 15));
console.log("Multiply:", multiply(12, 8));
console.log("Divide:", divide(100, 4));
console.log("Percentage (435/500):", calculatePercentage(435, 500) + "%");
