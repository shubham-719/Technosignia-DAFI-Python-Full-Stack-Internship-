# Day 19 — Student API testing and documentation

Start the [Day 18 PostgreSQL API](../Day18/). Import [Students.postman_collection.json](Students.postman_collection.json) into Postman and run the collection in order. Use a local practice database. The collection creates a sample student with a unique email, saves the returned ID, modifies that record and deletes it. An interrupted run may leave a sample row.

Base URL is `http://127.0.0.1:8000`. Use trailing slashes and send JSON request bodies with `Content-Type: application/json`.

| Method | Route | Result |
| --- | --- | --- |
| POST | /api/students/ | 201 with a generated ID |
| GET | /api/students/ | 200 with a JSON array |
| GET | /api/students/{id}/ | 200 with one student |
| PUT | /api/students/{id}/ | 200 after replacing all editable fields |
| PATCH | /api/students/{id}/ | 200 after changing selected fields |
| DELETE | /api/students/{id}/ | 204 with an empty body |

## Example POST or PUT body

```json
{"name":"Asha Patil","email":"asha@example.com","course":"MSc CS"}
```

For PATCH send `{"course":"Python"}`. A successful response contains the saved values and the original ID. A duplicate email, invalid email or missing required field on create produces 400 with field errors. Reading the deleted record returns 404.

## Command-line verification

From Day19 with Node.js installed, run the same collection using Newman.

```bat
npx newman run Students.postman_collection.json
```

Expected on a successful run: 10 requests, 14 assertions and zero failures.
