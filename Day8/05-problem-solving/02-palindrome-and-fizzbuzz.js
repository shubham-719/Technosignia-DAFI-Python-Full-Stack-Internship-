// Problem Solving: Palindrome check & FizzBuzz
function isPalindrome(input) {
  const clean = String(input).toLowerCase().replace(/[^a-z0-9]/g, "");
  const reversed = clean.split("").reverse().join("");
  return clean === reversed;
}

function fizzBuzz(n) {
  const output = [];
  for (let i = 1; i <= n; i++) {
    if (i % 15 === 0) output.push("FizzBuzz");
    else if (i % 3 === 0) output.push("Fizz");
    else if (i % 5 === 0) output.push("Buzz");
    else output.push(i);
  }
  return output.join(", ");
}

console.log("'Madam' palindrome?", isPalindrome("Madam"));
console.log("12321 palindrome?", isPalindrome(12321));
console.log("FizzBuzz (1..20):", fizzBuzz(20));
