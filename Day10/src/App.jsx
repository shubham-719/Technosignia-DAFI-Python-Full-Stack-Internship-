import React from "react";
import Header from "./components/Header.jsx";
import Home from "./components/Home.jsx";
import Footer from "./components/Footer.jsx";
import "./App.css";

export default function App() {
  return (
    <div className="site">
      <Header title="My React Website" subtitle="Learning React with Vite" />
      <Home
        heading="Welcome to React"
        description="This application demonstrates reusable functional components and props."
        student={{ name: "Shubham", course: "M.Sc. Computer Science" }}
      />
      <Footer message="© 2026 My React Website" />
    </div>
  );
}
