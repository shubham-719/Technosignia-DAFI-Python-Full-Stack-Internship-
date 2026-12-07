// Creating objects, dot/bracket notation, nested objects, and object methods
const student = {
  id: 101,
  name: "Shubham Surwase",
  course: "Full Stack Development",
  address: {
    city: "Pune",
    state: "Maharashtra"
  },
  marks: {
    html: 90,
    css: 86,
    javascript: 94
  },
  getTotalMarks() {
    return Object.values(this.marks).reduce((total, m) => total + m, 0);
  }
};

// Dot and bracket access
console.log("Name:", student.name);
console.log("City:", student.address.city);
console.log("JS Marks:", student["marks"]["javascript"]);

// Adding & updating properties
student.email = "shubham@example.com";
student.marks.css = 89;

console.log("Updated Total Marks:", student.getTotalMarks());
console.log("Object Keys:", Object.keys(student));
