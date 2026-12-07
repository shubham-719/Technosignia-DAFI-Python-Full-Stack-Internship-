// Practice: Arrow functions, Destructuring, Spread, and Rest operators

// 1. Arrow functions with implicit return
const calculateTax = (price, taxRate = 0.18) => Number((price * (1 + taxRate)).toFixed(2));

// 2. Object & Array Destructuring
const developer = {
  fullName: "Shubham Surwase",
  role: "Full Stack Developer",
  location: { city: "Mumbai", country: "India" },
  stack: ["JavaScript", "React", "Python", "MySQL"]
};

const {
  fullName,
  location: { city },
  stack: [primaryLang, secondaryLang, ...otherSkills]
} = developer;

console.log(`${fullName} (${city}) — Primary: ${primaryLang}, Secondary: ${secondaryLang}`);
console.log("Other Skills (via Rest):", otherSkills);

// 3. Spread operator for immutable updates and merging
const baseConfig = { env: "development", debug: true, timeout: 3000 };
const prodConfig = { ...baseConfig, env: "production", debug: false };
console.log("Merged Config:", prodConfig);

// 4. Rest parameters in functions
const sumAll = (...numbers) => numbers.reduce((total, n) => total + n, 0);
console.log("Sum via Rest:", sumAll(10, 20, 30, 40, 50));
console.log("Price with 18% GST:", calculateTax(1000));
