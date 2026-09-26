# SQL Built-in Functions Guide

SQL functions are predefined operations that allow you to **calculate, transform, search, aggregate, and manipulate data**.

A useful way to understand them is to divide them into:

1. **Aggregate Functions**
2. **String Functions**
3. **Numeric/Mathematical Functions**
4. **Date & Time Functions**
5. **Conditional Functions**
6. **NULL Functions**
7. **Conversion Functions**
8. **Window Functions**
9. **JSON Functions**
10. **System/Information Functions**

---

# 1. Aggregate Functions

Aggregate functions operate on **multiple rows** and return **one result**.

Suppose we have:

### `employees`

| id | name | department | salary |
|---:|---|---|---:|
| 1 | Rahul | IT | 50000 |
| 2 | Priya | IT | 60000 |
| 3 | Amit | HR | 40000 |
| 4 | Neha | HR | 45000 |
| 5 | Raj | IT | 70000 |

---

## `SUM()`

Calculates the total of a numeric column.

```sql
SELECT SUM(salary)
FROM employees;
```

Result:

```text
265000
```

### With condition

```sql
SELECT SUM(salary)
FROM employees
WHERE department = 'IT';
```

Result:

```text
180000
```

### Syntax

```sql
SUM(column_name)
```

### Important

`SUM()` ignores `NULL` values.

---

# 2. `AVG()`

Returns the average value.

```sql
SELECT AVG(salary)
FROM employees;
```

Calculation:

```text
(50000 + 60000 + 40000 + 45000 + 70000) / 5
```

Result:

```text
53000
```

### Syntax

```sql
AVG(column_name)
```

Example:

```sql
SELECT AVG(salary)
FROM employees
WHERE department = 'IT';
```

---

# 3. `MAX()`

Returns the largest value.

```sql
SELECT MAX(salary)
FROM employees;
```

Result:

```text
70000
```

Can also work with dates:

```sql
SELECT MAX(join_date)
FROM employees;
```

This returns the latest date.

---

# 4. `MIN()`

Returns the smallest value.

```sql
SELECT MIN(salary)
FROM employees;
```

Result:

```text
40000
```

Can also work with dates:

```sql
SELECT MIN(join_date)
FROM employees;
```

Returns the earliest date.

---

# 5. `COUNT()`

Counts rows/values.

There are several important variations.

## `COUNT(*)`

Counts **all rows**.

```sql
SELECT COUNT(*)
FROM employees;
```

Result:

```text
5
```

---

## `COUNT(column)`

Counts only non-NULL values.

```sql
SELECT COUNT(salary)
FROM employees;
```

If one salary is `NULL`, it won't be counted.

---

## `COUNT(DISTINCT column)`

Counts unique values.

```sql
SELECT COUNT(DISTINCT department)
FROM employees;
```

Result:

```text
2
```

---

# 6. `DISTINCT`

Technically, `DISTINCT` is not a function, but it is commonly used with aggregate functions.

```sql
SELECT DISTINCT department
FROM employees;
```

Result:

```text
IT
HR
```

With `COUNT()`:

```sql
SELECT COUNT(DISTINCT department)
FROM employees;
```

---

# 7. `GROUP BY`

`GROUP BY` is not a function, but it is extremely important with aggregate functions.

For example:

```sql
SELECT department, AVG(salary)
FROM employees
GROUP BY department;
```

Result:

| department | avg |
|---|---:|
| HR | 42500 |
| IT | 60000 |

The query means:

> Group employees by department and calculate the average salary for each department.

---

# 8. `HAVING`

`HAVING` filters **groups** after aggregation.

```sql
SELECT department, AVG(salary)
FROM employees
GROUP BY department
HAVING AVG(salary) > 50000;
```

Result:

| department | avg |
|---|---:|
| IT | 60000 |

### Difference

```sql
WHERE
```

filters rows **before** grouping.

```sql
HAVING
```

filters groups **after** grouping.

---

# String Functions

String functions work with text.

---

# 9. `UPPER()`

Converts text to uppercase.

```sql
SELECT UPPER(name)
FROM employees;
```

Result:

```text
RAHUL
PRIYA
AMIT
NEHA
RAJ
```

---

# 10. `LOWER()`

Converts text to lowercase.

```sql
SELECT LOWER(name)
FROM employees;
```

---

# 11. `LENGTH()`

Returns the number of characters.

```sql
SELECT LENGTH('Hello');
```

Result:

```text
5
```

Example:

```sql
SELECT name, LENGTH(name)
FROM employees;
```

⚠️ Behavior with Unicode/multibyte characters can vary by database.

---

# 12. `CHAR_LENGTH()`

Returns the number of characters rather than bytes.

```sql
SELECT CHAR_LENGTH('Hello');
```

In MySQL, for example:

```sql
LENGTH()
```

counts bytes, while:

```sql
CHAR_LENGTH()
```

counts characters.

---

# 13. `CONCAT()`

Combines strings.

```sql
SELECT CONCAT(name, ' - ', department)
FROM employees;
```

Example:

```text
Rahul - IT
Priya - IT
```

---

# 14. `CONCAT_WS()`

Concatenates strings with a separator.

```sql
SELECT CONCAT_WS(' - ', name, department, salary)
FROM employees;
```

Example:

```text
Rahul - IT - 50000
```

Mostly available in MySQL and some other databases.

---

# 15. `SUBSTRING()`

Extracts part of a string.

```sql
SELECT SUBSTRING('Database', 1, 4);
```

Result:

```text
Data
```

Syntax varies somewhat between databases.

Common form:

```sql
SUBSTRING(string, start, length)
```

---

# 16. `LEFT()`

Returns characters from the left.

```sql
SELECT LEFT('Database', 4);
```

Result:

```text
Data
```

---

# 17. `RIGHT()`

Returns characters from the right.

```sql
SELECT RIGHT('Database', 4);
```

Result:

```text
base
```

---

# 18. `TRIM()`

Removes spaces from the beginning and end.

```sql
SELECT TRIM('   Hello   ');
```

Result:

```text
Hello
```

---

# 19. `LTRIM()`

Removes spaces from the left.

```sql
SELECT LTRIM('   Hello');
```

---

# 20. `RTRIM()`

Removes spaces from the right.

```sql
SELECT RTRIM('Hello   ');
```

---

# 21. `REPLACE()`

Replaces part of a string.

```sql
SELECT REPLACE('Hello World', 'World', 'SQL');
```

Result:

```text
Hello SQL
```

Very useful for cleaning data.

```sql
SELECT REPLACE(phone, '-', '')
FROM users;
```

---

# 22. `REVERSE()`

Reverses a string.

```sql
SELECT REVERSE('Hello');
```

Result:

```text
olleH
```

---

# 23. `POSITION()` / `INSTR()`

Finds the position of a substring.

PostgreSQL/standard style:

```sql
SELECT POSITION('World' IN 'Hello World');
```

MySQL commonly:

```sql
SELECT INSTR('Hello World', 'World');
```

---

# 24. `LIKE`

Not technically a function, but essential for string searching.

```sql
SELECT *
FROM employees
WHERE name LIKE 'R%';
```

Meaning:

```text
Starts with R
```

### Wildcards

`%`

means zero or more characters.

```sql
LIKE 'R%'
```

Matches:

```text
Rahul
Raj
Rohan
```

`_`

means exactly one character.

```sql
LIKE 'R_j'
```

---

# Numeric Functions

---

# 25. `ROUND()`

Rounds a number.

```sql
SELECT ROUND(123.4567);
```

Result:

```text
123
```

Specify decimal places:

```sql
SELECT ROUND(123.4567, 2);
```

Result:

```text
123.46
```

---

# 26. `CEIL()` / `CEILING()`

Rounds upward.

```sql
SELECT CEIL(10.2);
```

Result:

```text
11
```

---

# 27. `FLOOR()`

Rounds downward.

```sql
SELECT FLOOR(10.9);
```

Result:

```text
10
```

---

# 28. `ABS()`

Returns absolute value.

```sql
SELECT ABS(-50);
```

Result:

```text
50
```

Useful for differences:

```sql
SELECT ABS(actual - expected)
FROM results;
```

---

# 29. `MOD()`

Returns the remainder.

```sql
SELECT MOD(10, 3);
```

Result:

```text
1
```

In many databases you can also use:

```sql
10 % 3
```

---

# 30. `POWER()`

Raises a number to a power.

```sql
SELECT POWER(2, 3);
```

Result:

```text
8
```

---

# 31. `SQRT()`

Square root.

```sql
SELECT SQRT(25);
```

Result:

```text
5
```

---

# 32. `SIGN()`

Returns the sign of a number.

```sql
SELECT SIGN(-10);
```

Result:

```text
-1
```

```sql
SELECT SIGN(10);
```

Result:

```text
1
```

```sql
SELECT SIGN(0);
```

Result:

```text
0
```

---

# 33. `RAND()` / `RANDOM()`

Generates a random number.

MySQL:

```sql
SELECT RAND();
```

PostgreSQL:

```sql
SELECT RANDOM();
```

---

# Date & Time Functions

These vary considerably between SQL databases.

---

# 34. `CURRENT_DATE`

Returns today's date.

```sql
SELECT CURRENT_DATE;
```

Example:

```text
2026-09-26
```

---

# 35. `CURRENT_TIME`

Returns current time.

```sql
SELECT CURRENT_TIME;
```

---

# 36. `CURRENT_TIMESTAMP`

Returns current date and time.

```sql
SELECT CURRENT_TIMESTAMP;
```

---

# 37. `NOW()`

Returns current date/time.

Common in MySQL/PostgreSQL.

```sql
SELECT NOW();
```

---

# 38. Extracting Date Parts

For example:

```sql
YEAR(date_column)
MONTH(date_column)
DAY(date_column)
```

Example:

```sql
SELECT YEAR(join_date)
FROM employees;
```

⚠️ Syntax differs across databases. PostgreSQL commonly uses:

```sql
EXTRACT(YEAR FROM join_date)
```

---

# 39. `EXTRACT()`

Extracts part of a date.

```sql
SELECT EXTRACT(YEAR FROM CURRENT_DATE);
```

Possible fields:

```text
YEAR
MONTH
DAY
HOUR
MINUTE
SECOND
```

---

# 40. Date Difference

Different databases use different functions.

MySQL:

```sql
DATEDIFF(end_date, start_date)
```

Example:

```sql
SELECT DATEDIFF('2026-09-26', '2026-09-20');
```

Result:

```text
6
```

PostgreSQL commonly:

```sql
DATE '2026-09-26' - DATE '2026-09-20'
```

---

# 41. Date Addition

MySQL:

```sql
DATE_ADD(date, INTERVAL 7 DAY)
```

Example:

```sql
SELECT DATE_ADD(CURRENT_DATE, INTERVAL 7 DAY);
```

PostgreSQL:

```sql
CURRENT_DATE + INTERVAL '7 days'
```

---

# Conditional Functions

These are extremely important in real-world SQL.

---

# 42. `CASE`

`CASE` is SQL's equivalent of `if / elif / else`.

```sql
SELECT
    name,
    salary,
    CASE
        WHEN salary >= 60000 THEN 'High'
        WHEN salary >= 45000 THEN 'Medium'
        ELSE 'Low'
    END AS salary_level
FROM employees;
```

Result:

| name | salary | salary_level |
|---|---:|---|
| Rahul | 50000 | Medium |
| Priya | 60000 | High |
| Amit | 40000 | Low |
| Neha | 45000 | Medium |
| Raj | 70000 | High |

---

# 43. `COALESCE()`

Returns the first non-NULL value.

```sql
SELECT COALESCE(phone, 'No Phone')
FROM users;
```

If:

```text
phone = NULL
```

then:

```text
No Phone
```

Another example:

```sql
SELECT COALESCE(discount, 0)
FROM products;
```

Very useful for handling missing data.

---

# 44. `NULLIF()`

Returns `NULL` when two values are equal.

```sql
SELECT NULLIF(10, 10);
```

Result:

```text
NULL
```

If different:

```sql
SELECT NULLIF(10, 20);
```

Result:

```text
10
```

---

# 45. `IFNULL()`

Common in MySQL.

```sql
SELECT IFNULL(phone, 'No Phone')
FROM users;
```

Equivalent conceptually to:

```sql
COALESCE(phone, 'No Phone')
```

For portable SQL, `COALESCE()` is generally preferable.

---

# Conversion Functions

---

# 46. `CAST()`

Converts one data type into another.

```sql
SELECT CAST('123' AS INTEGER);
```

Result:

```text
123
```

Example:

```sql
SELECT CAST(price AS DECIMAL(10,2))
FROM products;
```

---

# 47. `CONVERT()`

Another conversion function.

Syntax differs between database systems.

SQL Server:

```sql
SELECT CONVERT(INT, '123');
```

MySQL also supports `CONVERT()` but with somewhat different syntax/options.

---

# Window Functions

Window functions are one of the most important advanced SQL topics.

Unlike aggregate functions, they **do not collapse rows**.

Example:

```sql
SELECT
    name,
    department,
    salary,
    AVG(salary) OVER (PARTITION BY department) AS department_avg
FROM employees;
```

Result:

| name | department | salary | department_avg |
|---|---|---:|---:|
| Rahul | IT | 50000 | 60000 |
| Priya | IT | 60000 | 60000 |
| Raj | IT | 70000 | 60000 |
| Amit | HR | 40000 | 42500 |
| Neha | HR | 45000 | 42500 |

Notice that **every employee row remains**.

---

# 48. `ROW_NUMBER()`

Assigns a sequential number.

```sql
SELECT
    name,
    salary,
    ROW_NUMBER() OVER (ORDER BY salary DESC) AS rank_no
FROM employees;
```

Result:

| name | salary | rank_no |
|---|---:|---:|
| Raj | 70000 | 1 |
| Priya | 60000 | 2 |
| Rahul | 50000 | 3 |
| Neha | 45000 | 4 |
| Amit | 40000 | 5 |

---

# 49. `RANK()`

Assigns rankings but leaves gaps after ties.

```sql
SELECT
    name,
    salary,
    RANK() OVER (ORDER BY salary DESC)
FROM employees;
```

If salaries are:

```text
70000
60000
60000
40000
```

Ranks:

```text
1
2
2
4
```

---

# 50. `DENSE_RANK()`

Similar to `RANK()`, but doesn't leave gaps.

```text
70000 → 1
60000 → 2
60000 → 2
40000 → 3
```

---

# 51. `NTILE()`

Divides rows into groups/buckets.

```sql
SELECT
    name,
    salary,
    NTILE(4) OVER (ORDER BY salary DESC) AS bucket
FROM employees;
```

Useful for creating:

```text
Top 25%
Top 50%
Top 75%
Bottom 25%
```

---

# 52. `LAG()`

Gets a previous row's value.

```sql
SELECT
    name,
    salary,
    LAG(salary) OVER (ORDER BY salary) AS previous_salary
FROM employees;
```

Useful for:

```text
Current sales
Previous sales
Growth
```

For example:

```sql
SELECT
    month,
    sales,
    sales - LAG(sales) OVER (ORDER BY month) AS growth
FROM monthly_sales;
```

---

# 53. `LEAD()`

Gets the next row's value.

```sql
SELECT
    name,
    salary,
    LEAD(salary) OVER (ORDER BY salary) AS next_salary
FROM employees;
```

`LAG()` → previous row

`LEAD()` → next row

---

# 54. `FIRST_VALUE()`

Returns the first value in a window.

```sql
SELECT
    name,
    salary,
    FIRST_VALUE(salary) OVER (
        ORDER BY salary DESC
    ) AS highest_salary
FROM employees;
```

---

# 55. `LAST_VALUE()`

Returns the last value in a window.

```sql
LAST_VALUE(salary) OVER (...)
```

Be careful: window-frame behavior can make `LAST_VALUE()` behave unexpectedly if you don't explicitly define the frame.

---

# JSON Functions

Modern applications frequently store JSON data inside databases.

For example:

```json
{
    "name": "Utsav",
    "age": 21,
    "skills": ["Python", "SQL"]
}
```

Functions differ heavily by database.

PostgreSQL commonly provides:

```sql
json
jsonb
```

and operators/functions such as:

```sql
jsonb_extract_path()
```

Example:

```sql
SELECT data->>'name'
FROM users;
```

MySQL has functions such as:

```sql
JSON_EXTRACT()
JSON_OBJECT()
JSON_ARRAY()
JSON_SET()
```

Example:

```sql
SELECT JSON_EXTRACT(data, '$.name')
FROM users;
```

---

# SQL Information/System Functions

These provide information about the database/session.

Examples vary by DBMS.

### MySQL

```sql
SELECT DATABASE();
```

Returns the current database.

```sql
SELECT USER();
```

Returns the current user.

```sql
SELECT VERSION();
```

Returns database version.

### PostgreSQL

```sql
SELECT current_database();
```

```sql
SELECT current_user;
```

```sql
SELECT version();
```

---

# Important SQL Operators

These aren't functions, but you should learn them alongside functions.

## Comparison

```sql
=
<>
!=
>
<
>=
<=
```

Example:

```sql
SELECT *
FROM employees
WHERE salary >= 50000;
```

---

# Logical Operators

## `AND`

```sql
WHERE salary > 40000
AND department = 'IT';
```

Both conditions must be true.

---

## `OR`

```sql
WHERE department = 'IT'
OR department = 'HR';
```

At least one must be true.

---

## `NOT`

```sql
WHERE NOT department = 'HR';
```

---

# `IN`

Checks whether a value exists in a list.

```sql
SELECT *
FROM employees
WHERE department IN ('IT', 'HR', 'Finance');
```

Instead of:

```sql
WHERE department = 'IT'
OR department = 'HR'
OR department = 'Finance'
```

---

# `BETWEEN`

Checks a range.

```sql
SELECT *
FROM employees
WHERE salary BETWEEN 40000 AND 60000;
```

---

# `IS NULL`

Checks for NULL.

```sql
SELECT *
FROM employees
WHERE phone IS NULL;
```

Don't write:

```sql
WHERE phone = NULL
```

That is incorrect SQL logic.

Use:

```sql
IS NULL
```

or:

```sql
IS NOT NULL
```

---

# `EXISTS`

Checks whether a subquery returns at least one row.

```sql
SELECT *
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.id
);
```

Meaning:

> Return customers who have at least one order.

---

# Subqueries

A query inside another query.

```sql
SELECT *
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);
```

Meaning:

> Find employees whose salary is greater than the company's average salary.

---

# `UNION`

Combines results from two queries and removes duplicates.

```sql
SELECT name FROM employees
UNION
SELECT name FROM managers;
```

---

# `UNION ALL`

Combines results but keeps duplicates.

```sql
SELECT name FROM employees
UNION ALL
SELECT name FROM managers;
```

Usually faster than `UNION` because it doesn't need to remove duplicates.

---

# SQL Function Cheat Sheet

| Function | Purpose |
|---|---|
| `SUM()` | Total |
| `AVG()` | Average |
| `MIN()` | Minimum |
| `MAX()` | Maximum |
| `COUNT()` | Count |
| `COUNT(DISTINCT)` | Count unique values |
| `UPPER()` | Uppercase |
| `LOWER()` | Lowercase |
| `LENGTH()` | String length |
| `CHAR_LENGTH()` | Character count |
| `CONCAT()` | Join strings |
| `SUBSTRING()` | Extract string |
| `LEFT()` | Left characters |
| `RIGHT()` | Right characters |
| `TRIM()` | Remove surrounding spaces |
| `LTRIM()` | Remove left spaces |
| `RTRIM()` | Remove right spaces |
| `REPLACE()` | Replace text |
| `REVERSE()` | Reverse text |
| `ROUND()` | Round number |
| `CEIL()` | Round up |
| `FLOOR()` | Round down |
| `ABS()` | Absolute value |
| `MOD()` | Remainder |
| `POWER()` | Power |
| `SQRT()` | Square root |
| `CURRENT_DATE` | Current date |
| `CURRENT_TIME` | Current time |
| `CURRENT_TIMESTAMP` | Current date/time |
| `NOW()` | Current date/time |
| `EXTRACT()` | Extract date part |
| `DATEDIFF()` | Date difference |
| `DATE_ADD()` | Add date interval |
| `CASE` | Conditional logic |
| `COALESCE()` | First non-NULL value |
| `NULLIF()` | NULL when equal |
| `IFNULL()` | Replace NULL |
| `CAST()` | Convert data type |
| `CONVERT()` | Convert data type |
| `ROW_NUMBER()` | Sequential row number |
| `RANK()` | Ranking with gaps |
| `DENSE_RANK()` | Ranking without gaps |
| `NTILE()` | Divide into buckets |
| `LAG()` | Previous row |
| `LEAD()` | Next row |
| `FIRST_VALUE()` | First window value |
| `LAST_VALUE()` | Last window value |

---

# The Most Important Ones to Learn First

If you're learning SQL for **data analysis**, don't try to memorize everything at once.

Learn them in this order:

### Level 1 — Essential

```sql
COUNT()
SUM()
AVG()
MIN()
MAX()
```

### Level 2 — Data Cleaning

```sql
UPPER()
LOWER()
TRIM()
REPLACE()
CONCAT()
COALESCE()
```

### Level 3 — Filtering & Grouping

```sql
WHERE
GROUP BY
HAVING
DISTINCT
CASE
IN
BETWEEN
LIKE
IS NULL
```

### Level 4 — Dates

```sql
CURRENT_DATE
CURRENT_TIMESTAMP
EXTRACT()
DATEDIFF()
DATE_ADD()
```

### Level 5 — Advanced Analytics

```sql
ROW_NUMBER()
RANK()
DENSE_RANK()
LAG()
LEAD()
NTILE()
```

The **core pattern** you'll use constantly in data analysis is:

```sql
SELECT
    department,
    COUNT(*) AS employees,
    SUM(salary) AS total_salary,
    AVG(salary) AS average_salary,
    MIN(salary) AS minimum_salary,
    MAX(salary) AS maximum_salary
FROM employees
WHERE salary > 30000
GROUP BY department
HAVING AVG(salary) > 40000
ORDER BY average_salary DESC;
```

This single query combines **filtering → aggregation → grouping → post-aggregation filtering → sorting**, which covers a huge portion of practical SQL work.