# Day 17 — Django REST Framework Fundamentals

## 1. Django project and apps
A project holds site-wide settings and root URL configuration. An app contains a focused feature, such as student APIs.

## 2. URL routing
URL patterns map request paths to view functions or classes. The root project can include an app's URL configuration.

## 3. Views and API views
A view receives an HTTP request and returns a response. DRF's `@api_view` decorator makes a function-based view handle specified HTTP methods and provides DRF request/response behavior.

## 4. Serializers
A serializer converts Python objects to JSON-compatible representations and validates incoming data. `many=True` serializes a list of objects.

## 5. Request and response
A request contains information sent by the client. A response contains returned data and an HTTP status code. DRF's `Response` renders data according to content negotiation.

## 6. HTTP methods
GET retrieves data; POST creates data; PUT replaces a resource; PATCH partially updates it; DELETE removes it. This exercise implements GET endpoints.

## 7. Development server
`python manage.py runserver` starts Django's local development server. It is intended for development, not production deployment.
