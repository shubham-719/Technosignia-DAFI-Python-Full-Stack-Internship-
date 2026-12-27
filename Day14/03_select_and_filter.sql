-- Display all students
SELECT * FROM students;

-- Select specific columns
SELECT student_id, full_name, email FROM students;

-- WHERE: filter by city
SELECT * FROM students WHERE city = 'Latur';

-- Comparison filter
SELECT * FROM students WHERE marks >= 80;

-- AND / OR
SELECT * FROM students WHERE city = 'Latur' AND marks >= 75;
SELECT * FROM students WHERE city = 'Pune' OR city = 'Solapur';

-- LIKE: search names beginning with S
SELECT * FROM students WHERE full_name LIKE 'S%';

-- ORDER BY
SELECT * FROM students ORDER BY marks DESC;

-- LIMIT
SELECT * FROM students ORDER BY marks DESC LIMIT 3;

-- JOIN: show student and course names
SELECT s.student_id, s.full_name, c.course_name
FROM students AS s
LEFT JOIN courses AS c ON s.course_id = c.course_id;

-- Count students in each course
SELECT c.course_name, COUNT(s.student_id) AS total_students
FROM courses AS c
LEFT JOIN students AS s ON c.course_id = s.course_id
GROUP BY c.course_id, c.course_name
ORDER BY c.course_name;
