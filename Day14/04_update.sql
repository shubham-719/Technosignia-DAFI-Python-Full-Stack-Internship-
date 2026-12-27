-- Update a student's city and phone using the primary key
UPDATE students
SET city = 'Mumbai', phone = '9876599999'
WHERE student_id = 1;

-- Verify the update
SELECT * FROM students WHERE student_id = 1;
