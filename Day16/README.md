# Day 16 — Backend Development Introduction

## Windows setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/api/status/`.

Expected JSON:
```json
{"message":"Backend is running","method":"GET","status":"success"}
```

This starter project demonstrates a Django project, app, URL routing, a view, request handling and a JSON response. Day 17 adds Django REST Framework serializers and API views.
