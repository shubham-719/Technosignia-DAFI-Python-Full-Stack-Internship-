// Problem Solving: Second largest element & word frequency counter
function findSecondLargest(nums) {
  let largest = -Infinity;
  let second = -Infinity;

  for (const n of nums) {
    if (n > largest) {
      second = largest;
      largest = n;
    } else if (n > second && n < largest) {
      second = n;
    }
  }
  return second === -Infinity ? null : second;
}

function countWords(sentence) {
  const words = sentence.toLowerCase().match(/\b\w+\b/g) || [];
  const freq = {};
  for (const w of words) {
    freq[w] = (freq[w] || 0) + 1;
  }
  return freq;
}

console.log("Second largest:", findSecondLargest([14, 35, 10, 35, 28, 9]));
console.log("Word counts:", countWords("JavaScript is fun and JavaScript is powerful"));
