-- Delete one selected student using the primary key
-- Run this script only after completing the SELECT and UPDATE exercises.
DELETE FROM students
WHERE student_id = 5;

-- Verify deletion
SELECT * FROM students ORDER BY student_id;

-- DROP example (destructive): uncomment only if you intentionally want
-- to remove the table and all its data.
-- DROP TABLE students;
