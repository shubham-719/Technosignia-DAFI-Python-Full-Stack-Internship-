-- Add a constraint example (email is already UNIQUE in table definition)
-- Add a new column
ALTER TABLE students ADD COLUMN guardian_name VARCHAR(100);

-- Change a column's type example
ALTER TABLE students ALTER COLUMN guardian_name TYPE VARCHAR(150);

-- Constraint examples are in 01_create_tables.sql:
-- PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK, DEFAULT.
