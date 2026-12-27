import React from "react";

export default function Home({ heading, description, student }) {
  return (
    <main className="home">
      <h2>{heading}</h2>
      <p>{description}</p>
      <section className="student-card">
        <h3>Student Information</h3>
        <p><strong>Name:</strong> {student.name}</p>
        <p><strong>Course:</strong> {student.course}</p>
      </section>
    </main>
  );
}
