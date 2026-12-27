# Day 17 — Django REST Framework Fundamentals

## 1. Setup on Windows
Open this folder in VS Code. In Terminal run:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## 2. Test endpoints
- Hello World: `http://127.0.0.1:8000/api/hello/`
- Sample students: `http://127.0.0.1:8000/api/students/`

Use GET in a browser or Postman. The Student endpoint returns database records if any exist; otherwise it returns three validated sample records.

## 3. Run automated tests
```bash
python manage.py test
```

## 4. Key files
- `student_api/settings.py`: project configuration and installed apps.
- `student_api/urls.py`: root URL routing.
- `students/serializers.py`: model-to-JSON serializer.
- `students/views.py`: API endpoint logic.
- `students/urls.py`: app endpoint routes.
- `students/models.py`: database model.

**Expected output:** a working Django application with a Hello World API and sample Student API.
