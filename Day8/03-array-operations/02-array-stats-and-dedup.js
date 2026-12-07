// Array aggregation, sorting, reversal, and duplicate removal
const scores = [78, 92, 85, 92, 64, 88, 78, 95];

function getArrayStats(arr) {
  let min = arr[0];
  let max = arr[0];
  let sum = 0;

  for (const val of arr) {
    if (val < min) min = val;
    if (val > max) max = val;
    sum += val;
  }

  return {
    min,
    max,
    sum,
    average: Number((sum / arr.length).toFixed(2))
  };
}

const uniqueScores = [...new Set(scores)];
const ascending = [...uniqueScores].sort((a, b) => a - b);
const descending = [...uniqueScores].sort((a, b) => b - a);

console.log("Stats:", getArrayStats(scores));
console.log("Unique:", uniqueScores);
console.log("Ascending:", ascending);
console.log("Descending:", descending);
