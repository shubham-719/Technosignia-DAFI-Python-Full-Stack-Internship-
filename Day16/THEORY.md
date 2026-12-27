# Day 16 — Backend Development Introduction

## 1. Backend development
The backend runs on a server and handles application logic, data access, authentication and API responses.

## 2. Client-server communication
A client (browser or frontend app) sends an HTTP request to a server. The server processes it and returns an HTTP response.

## 3. HTTP methods
- GET: read data.
- POST: create data.
- PUT: replace/update a resource.
- PATCH: partially update a resource.
- DELETE: remove a resource.

## 4. HTTP status codes
- 200 OK: request succeeded.
- 201 Created: resource created.
- 400 Bad Request: invalid request.
- 404 Not Found: resource not found.
- 500 Internal Server Error: server-side failure.

## 5. REST and JSON
REST is an architectural style for designing network APIs around resources. JSON is a common text format for sending structured data.

## 6. Django architecture
A Django project contains configuration for the whole site. A Django app groups a feature. URL patterns route requests to views. Models define database structure. Serializers convert and validate API data when using Django REST Framework.

## 7. Virtual environments and pip
A virtual environment isolates project dependencies. `pip` installs Python packages.

## 8. React and backend
A React frontend can call a backend endpoint using `fetch()` or a library such as Axios, then read the JSON response.
