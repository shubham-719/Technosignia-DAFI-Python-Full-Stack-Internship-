# Day 15 — Advanced SQL

## 1. Aggregate functions
- `COUNT()` counts rows or non-NULL values.
- `SUM()` totals numeric values.
- `AVG()` calculates the average.
- `MIN()` returns the smallest value.
- `MAX()` returns the largest value.

## 2. GROUP BY and HAVING
`GROUP BY` groups rows with matching values. `HAVING` filters groups after aggregation; `WHERE` filters rows before grouping.

## 3. Joins
- `INNER JOIN`: matching rows from both tables.
- `LEFT JOIN`: every row from the left table and matching right-side data.
- `RIGHT JOIN`: every row from the right table and matching left-side data.

## 4. Subqueries
A subquery is a query nested inside another SQL query. It can be used with operators such as `IN` and comparisons.

## 5. Indexes
An index can speed up data retrieval, but uses storage and can make writes slower. Index columns that are frequently searched or joined.

## 6. Normalization
Normalization organizes data to reduce unnecessary duplication and update anomalies. In this exercise, course details are stored once in `courses` and referenced by `students`.
