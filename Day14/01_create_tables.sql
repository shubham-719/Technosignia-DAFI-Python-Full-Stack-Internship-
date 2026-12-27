-- Create database separately in pgAdmin / psql:
-- CREATE DATABASE student_management_day14;

CREATE TABLE courses (
    course_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL UNIQUE,
    duration_months INTEGER NOT NULL CHECK (duration_months > 0)
);

CREATE TABLE students (
    student_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    city VARCHAR(80) DEFAULT 'Latur',
    course_id INTEGER REFERENCES courses(course_id) ON DELETE SET NULL,
    marks NUMERIC(5,2) CHECK (marks BETWEEN 0 AND 100),
    admission_date DATE NOT NULL DEFAULT CURRENT_DATE
);

-- ALTER example: add a column
ALTER TABLE students ADD COLUMN phone VARCHAR(20);
