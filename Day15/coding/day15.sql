-- Day 15: Advanced SQL
CREATE DATABASE IF NOT EXISTS internship_day15;
USE internship_day15;

CREATE TABLE IF NOT EXISTS courses (
    course_id INT AUTO_INCREMENT PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL UNIQUE,
    fee DECIMAL(10,2) NOT NULL
);

CREATE TABLE IF NOT EXISTS students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    city VARCHAR(80),
    marks DECIMAL(5,2),
    course_id INT,
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

INSERT INTO courses (course_name, fee) VALUES
('Python', 12000), ('SQL', 8000), ('Web Development', 15000);

INSERT INTO students (student_name, city, marks, course_id) VALUES
('Shubham', 'Latur', 88, 1),
('Rahul', 'Pune', 76, 2),
('Amit', 'Latur', 91, 1),
('Sneha', 'Mumbai', 84, 3),
('Priya', 'Pune', 69, 2),
('Kiran', 'Latur', 73, 3);

-- Aggregate functions
SELECT COUNT(*) AS total_students FROM students;
SELECT SUM(marks) AS total_marks FROM students;
SELECT AVG(marks) AS average_marks FROM students;
SELECT MIN(marks) AS minimum_marks, MAX(marks) AS maximum_marks FROM students;

-- GROUP BY: count students in each city
SELECT city, COUNT(*) AS student_count
FROM students
GROUP BY city;

-- HAVING: show cities with at least two students
SELECT city, COUNT(*) AS student_count
FROM students
GROUP BY city
HAVING COUNT(*) >= 2;

-- INNER JOIN: students with their course
SELECT s.student_id, s.student_name, c.course_name, c.fee
FROM students AS s
INNER JOIN courses AS c ON s.course_id = c.course_id;

-- LEFT JOIN: include students even if course is not assigned
SELECT s.student_name, c.course_name
FROM students AS s
LEFT JOIN courses AS c ON s.course_id = c.course_id;

-- RIGHT JOIN: include every course
SELECT s.student_name, c.course_name
FROM students AS s
RIGHT JOIN courses AS c ON s.course_id = c.course_id;

-- Subquery: students scoring above the overall average
SELECT student_name, marks
FROM students
WHERE marks > (SELECT AVG(marks) FROM students);

-- Subquery with IN: students enrolled in Python
SELECT student_name
FROM students
WHERE course_id IN (
    SELECT course_id FROM courses WHERE course_name = 'Python'
);

-- Index basics
CREATE INDEX idx_students_city ON students(city);
CREATE INDEX idx_students_marks ON students(marks);

-- Inspect indexes (MySQL)
SHOW INDEX FROM students;

-- Normalization demonstration: course_name and fee are kept in courses,
-- while students stores only course_id as a foreign key.
