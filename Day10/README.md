# Day 10 - React Introduction

## Requirements
- Node.js LTS and npm

## Run locally
```bash
npm install
npm run dev
```

Open the local URL printed by Vite (usually http://localhost:5173).

## Production build
```bash
npm run build
```

This project was created for Day 10 practical tasks.

## Project structure

- `src/main.jsx` starts React and renders `App`.
- `src/App.jsx` combines the page components and passes their data as props.
- `src/components/` contains the reusable `Header`, `Home`, and `Footer` functional components.
- `src/index.css` and `src/App.css` contain the styles.
- `public/` holds static files served directly by Vite without processing. Reference them from the site root, for example `/example.txt`.
- `index.html` is Vite's entry HTML file.

React builds interfaces from reusable components. JSX lets those components describe their output with HTML-like syntax, and props let a parent component pass data to its children. Vite provides the local development server and production build.
