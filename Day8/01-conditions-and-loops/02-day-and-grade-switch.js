// Demonstrates switch-case and conditional ranges
function getGrade(marks) {
  if (marks < 0 || marks > 100) return "Invalid Marks";
  if (marks >= 90) return "A+";
  if (marks >= 80) return "A";
  if (marks >= 70) return "B";
  if (marks >= 60) return "C";
  if (marks >= 40) return "D";
  return "F";
}

function getDayType(dayNumber) {
  switch (dayNumber) {
    case 1:
    case 7:
      return "Weekend";
    case 2:
    case 3:
    case 4:
    case 5:
    case 6:
      return "Weekday";
    default:
      return "Invalid Day";
  }
}

console.log("Marks 84 -> Grade:", getGrade(84));
console.log("Day 6 ->", getDayType(6));
console.log("Day 7 ->", getDayType(7));
