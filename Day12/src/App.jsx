import React from "react";
import { BrowserRouter, Routes, Route, NavLink, useParams } from "react-router-dom";
import "./App.css";

function Layout({ children }) {
  return (
    <>
      <header className="topbar">
        <div className="brand">Student Portal</div>
        <nav>
          <NavLink to="/">Home</NavLink>
          <NavLink to="/about">About</NavLink>
          <NavLink to="/students">Students</NavLink>
          <NavLink to="/contact">Contact</NavLink>
        </nav>
      </header>
      <main className="content">{children}</main>
      <footer className="footer">Day 12 - React Router practical</footer>
    </>
  );
}

function Home() {
  return <section className="card"><h1>Home</h1><p>Welcome to the Student Portal. Use the navigation links to visit each page.</p></section>;
}
function About() {
  return <section className="card"><h1>About</h1><p>This sample application demonstrates client-side routing with React Router.</p></section>;
}
const studentList = [
  { id: "101", name: "Aarav Patil", course: "B.Sc. Computer Science" },
  { id: "102", name: "Sana Shaikh", course: "M.Sc. Computer Science" },
  { id: "103", name: "Rohan Deshmukh", course: "BCA" }
];
function Students() {
  return (
    <section className="card">
      <h1>Students</h1>
      <p>Select a student to view the dynamic route.</p>
      <ul>{studentList.map(student => <li key={student.id}><NavLink to={`/students/${student.id}`}>{student.name} (ID: {student.id})</NavLink></li>)}</ul>
    </section>
  );
}
function StudentDetails() {
  const { studentId } = useParams();
  const student = studentList.find(item => item.id === studentId);
  if (!student) return <NotFound />;
  return <section className="card"><h1>Student Details</h1><p><strong>ID:</strong> {student.id}</p><p><strong>Name:</strong> {student.name}</p><p><strong>Course:</strong> {student.course}</p></section>;
}
function Contact() {
  return <section className="card"><h1>Contact</h1><p>Email: support@studentportal.example</p><p>Phone: +91 00000 00000 (sample)</p></section>;
}
function NotFound() {
  return <section className="card"><h1>404 - Page Not Found</h1><p>The page you requested does not exist.</p><NavLink to="/">Return to Home</NavLink></section>;
}

export default function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/students" element={<Students />} />
          <Route path="/students/:studentId" element={<StudentDetails />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </Layout>
    </BrowserRouter>
  );
}
