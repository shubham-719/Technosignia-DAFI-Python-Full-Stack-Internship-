// Array operations: push, pop, shift, unshift, splice, slice, indexOf, includes
const skills = ["HTML", "CSS", "JavaScript"];

skills.push("Python");       // Add to end
skills.unshift("Git");       // Add to start
console.log("After additions:", skills);

const removedEnd = skills.pop();
console.log("Popped:", removedEnd, "| Current:", skills);

skills.splice(2, 1, "Modern JS"); // Replace element at index 2
console.log("After splice:", skills);

console.log("Includes 'CSS'?", skills.includes("CSS"));
console.log("Index of 'Modern JS':", skills.indexOf("Modern JS"));
console.log("Slice (1..3):", skills.slice(1, 3));
