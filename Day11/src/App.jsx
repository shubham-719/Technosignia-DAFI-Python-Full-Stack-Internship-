import React, { useState } from "react";
import "./App.css";

const courses = ["B.Sc. Computer Science", "M.Sc. Computer Science", "BCA", "MCA"];

export default function App() {
  const [form, setForm] = useState({ name: "", email: "", course: "" });
  const [errors, setErrors] = useState({});
  const [submittedStudent, setSubmittedStudent] = useState(null);

  function handleChange(event) {
    const { name, value } = event.target;
    setForm(current => ({ ...current, [name]: value }));
  }

  function validate() {
    const next = {};
    if (!form.name.trim()) next.name = "Please enter the student's name.";
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) next.email = "Enter a valid email address.";
    if (!form.course) next.course = "Please select a course.";
    return next;
  }

  function handleSubmit(event) {
    event.preventDefault();
    const nextErrors = validate();
    setErrors(nextErrors);
    if (Object.keys(nextErrors).length === 0) {
      setSubmittedStudent({ ...form });
      setForm({ name: "", email: "", course: "" });
    } else {
      setSubmittedStudent(null);
    }
  }

  return (
    <main className="container">
      <header className="page-header">
        <p className="eyebrow">DAY 11 PRACTICAL</p>
        <h1>Student Registration</h1>
        <p>React state, controlled inputs, events and form validation</p>
      </header>

      <section className="panel">
        <form onSubmit={handleSubmit} noValidate>
          <label htmlFor="name">Student name</label>
          <input id="name" name="name" value={form.name} onChange={handleChange} placeholder="Enter full name" />
          {errors.name && <small className="error">{errors.name}</small>}

          <label htmlFor="email">Email address</label>
          <input id="email" name="email" type="email" value={form.email} onChange={handleChange} placeholder="student@example.com" />
          {errors.email && <small className="error">{errors.email}</small>}

          <label htmlFor="course">Course</label>
          <select id="course" name="course" value={form.course} onChange={handleChange}>
            <option value="">Select a course</option>
            {courses.map(course => <option key={course} value={course}>{course}</option>)}
          </select>
          {errors.course && <small className="error">{errors.course}</small>}

          <button type="submit">Register Student</button>
        </form>
      </section>

      {submittedStudent && (
        <section className="panel success" aria-live="polite">
          <h2>Registration successful</h2>
          <p><strong>Name:</strong> {submittedStudent.name}</p>
          <p><strong>Email:</strong> {submittedStudent.email}</p>
          <p><strong>Course:</strong> {submittedStudent.course}</p>
        </section>
      )}
    </main>
  );
}
