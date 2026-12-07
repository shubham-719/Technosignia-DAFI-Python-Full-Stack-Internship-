// Functions for area, temperature conversion, and simple/compound interest
function circleMetrics(radius) {
  const area = Math.PI * radius * radius;
  const circumference = 2 * Math.PI * radius;
  return {
    area: Number(area.toFixed(2)),
    circumference: Number(circumference.toFixed(2))
  };
}

function simpleInterest(principal, rate, years) {
  return (principal * rate * years) / 100;
}

function celsiusToFahrenheit(c) {
  return (c * 9) / 5 + 32;
}

console.log("Circle (r=5):", circleMetrics(5));
console.log("Simple Interest (10000, 7.5%, 3 yrs):", simpleInterest(10000, 7.5, 3));
console.log("37°C in Fahrenheit:", celsiusToFahrenheit(37));
