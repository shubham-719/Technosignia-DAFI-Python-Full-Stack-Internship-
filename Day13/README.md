# Day 13 - Database Fundamentals (PostgreSQL)

## Database design
Database: `student_management`

### Tables and fields
- `students`: student_id (primary key), full_name, email (unique), phone, date_of_birth, created_at
- `courses`: course_id (primary key), course_name (unique), duration_months, fees
- `enrollments`: enrollment_id (primary key), student_id (foreign key), course_id (foreign key), enrollment_date, status

### Relationship
A student can have multiple enrollments and a course can have multiple enrollments. The `enrollments` table resolves the many-to-many relationship between students and courses.

## Run
1. Install PostgreSQL and open pgAdmin or SQL Shell (psql).
2. Create a database named `student_management`.
3. Connect to it and execute `schema.sql`.
4. Review `erd.mmd` for the ER diagram (Mermaid ER diagram source).
