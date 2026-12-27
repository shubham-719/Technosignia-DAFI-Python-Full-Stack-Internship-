import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import "./style.css";

const base = "http://127.0.0.1:8000/api/students/";
const blank = { name: "", email: "", course: "" };

async function request(method, id, data) {
  const response = await fetch(id ? base + id + "/" : base, {
    method,
    headers: data ? { "Content-Type": "application/json" } : {},
    body: data ? JSON.stringify(data) : undefined,
  });
  if (response.status === 204) return;
  const json = await response.json();
  if (!response.ok) {
    throw new Error(Object.entries(json).map(([key, value]) => key + ": " + value).join(" "));
  }
  return json;
}

function Directory() {
  const [rows, setRows] = useState([]);
  const [form, setForm] = useState(blank);
  const [busy, setBusy] = useState(true);
  const [message, setMessage] = useState("Loading students…");
  const [query, setQuery] = useState("");

  async function run(action) {
    setBusy(true);
    try {
      await action();
    } catch (error) {
      setMessage(error.message === "Failed to fetch" ? "Start the Day 18 API and reload." : error.message);
    } finally {
      setBusy(false);
    }
  }

  useEffect(() => {
    run(async () => {
      setRows(await request("GET"));
      setMessage("");
    });
  }, []);

  function save(event) {
    event.preventDefault();
    run(async () => {
      const { id, ...fields } = form;
      const saved = await request(id ? "PUT" : "POST", id, fields);
      setRows(old => id ? old.map(row => row.id === id ? saved : row) : [...old, saved]);
      setForm(blank);
      setQuery("");
      setMessage(saved.name + " saved.");
    });
  }

  function remove(student) {
    if (!window.confirm("Delete " + student.name + " from the directory?")) return;
    run(async () => {
      await request("DELETE", student.id);
      setRows(old => old.filter(row => row.id !== student.id));
      if (form.id === student.id) setForm(blank);
      setMessage(student.name + " deleted.");
    });
  }

  const visible = rows.filter(row =>
    [row.name, row.email, row.course].join(" ").toLowerCase().includes(query.toLowerCase())
  );

  return <main>
    <header><small>ACADEMIC RECORDS / DAY 20</small><h1>Student directory</h1></header>
    <p role="status">{message}</p>
    <div className="layout">
      <form onSubmit={save}>
        <h2>{form.id ? "Edit student" : "Add student"}</h2>
        {Object.keys(blank).map(key => <label key={key}>{key}
          <input required disabled={busy} type={key === "email" ? "email" : "text"}
            maxLength={key === "email" ? 254 : 100} value={form[key]}
            onChange={e => setForm({...form, [key]: e.target.value})}/>
        </label>)}
        <button disabled={busy}>{form.id ? "Save changes" : "Add student"}</button>
        {form.id && <button type="button" disabled={busy} className="link"
          onClick={() => setForm(blank)}>Cancel</button>}
      </form>
      <section>
        <h2>Students ({visible.length})</h2>
        <input type="search" aria-label="Search students" placeholder="Search name, course or email"
          value={query} onChange={e => setQuery(e.target.value)}/>
        {!busy && !visible.length && <p>{query ? "No matches." : "Add your first student."}</p>}
        {visible.map(row => <article key={row.id}>
          <div><strong>{row.name}</strong><br/>{row.course} · {row.email}</div>
          <div><button className="link" disabled={busy} onClick={() => {
            setForm(row); setMessage(""); document.querySelector("form input").focus();
          }}>Edit</button>
          <button className="link danger" disabled={busy} onClick={() => remove(row)}>Delete</button></div>
        </article>)}
      </section>
    </div>
  </main>;
}

createRoot(document.getElementById("root")).render(<Directory/>);
