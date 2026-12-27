# Day 20 — Student Management Application

A React directory for creating, viewing, editing, searching and deleting student records. The browser calls the [Day 18 Django API](../Day18/) and Django stores the records in PostgreSQL. Use sample data on localhost only.

## Run on Windows

**Terminal 1** — Complete the [first-time setup](../Day18/README.md) once. To restart the backend from the repository root, run:

```bat
cd Day18
venv\Scripts\activate.bat
python manage.py runserver
```

**Terminal 2** — From the repository root with Node.js 22.12 or newer:

```bat
cd Day20
npm ci
npm run dev
```

Open [the directory](http://localhost:5173/). The API uses port 8000. The browser origin on port 5173 is allowed by the backend. Keep both terminals open. Run `npm run build` in Day20 for a production build of the frontend.

## Check the workflow

1. Add a student with a name, course and unique email.
2. Refresh to verify the saved record, then search by email.
3. Choose Edit, change the course and save. Verify the new course after refreshing.
4. Try adding the same email again. The form should display a validation error.
5. Select Delete and confirm. Refresh to verify removal.

See [Day 19](../Day19/) for API examples and automated checks.
