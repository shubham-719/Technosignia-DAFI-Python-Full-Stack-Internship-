# Day 18 — PostgreSQL and Student CRUD

This Django REST Framework API supplies the [Day 19 collection](../Day19/) and [Day 20 React directory](../Day20/). Use fictional data on localhost. The API allows unauthenticated writes for this exercise.

## First run on Windows

1. In pgAdmin, create an empty database named `student_db` owned by your development user. Check the server port with `SHOW port;`.
2. Open CMD at the repository root. Use Python 3.12 or 3.13.

```bat
cd Day18
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
if not exist .env copy .env.example .env
notepad .env
```

3. Set your PostgreSQL username, password and port in the local file. Never commit it. Run the following in the same terminal.

```bat
python manage.py migrate
python manage.py check
python manage.py runserver
```

Visit [the student list](http://127.0.0.1:8000/api/students/). An empty database returns `[]`. On later runs, activate the environment in Day18 and start the server. Leave it running while using Days 19 and 20.

## Data and verification

The initial migration creates the student table. Django generates the ID. Name and course are required, and email addresses are normalized to lowercase and must be unique. The serializer validates requests and the viewset supplies the CRUD actions.

Run `python manage.py test students` using a development role with permission to create a temporary test database. The tests cover CRUD, duplicate email and invalid email.
