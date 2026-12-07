// Problem Solving: Fibonacci sequence & Prime number generator
function generateFibonacci(terms) {
  if (terms <= 0) return [];
  if (terms === 1) return [0];
  const seq = [0, 1];
  for (let i = 2; i < terms; i++) {
    seq.push(seq[i - 1] + seq[i - 2]);
  }
  return seq;
}

function isPrime(n) {
  if (n < 2) return false;
  for (let i = 2; i * i <= n; i++) {
    if (n % i === 0) return false;
  }
  return true;
}

function primesUpTo(limit) {
  const primes = [];
  for (let n = 2; n <= limit; n++) {
    if (isPrime(n)) primes.push(n);
  }
  return primes;
}

console.log("First 10 Fibonacci:", generateFibonacci(10));
console.log("Primes up to 50:", primesUpTo(50));
