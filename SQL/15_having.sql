-- HAVING filters groups after aggregation.
SELECT department_id, COUNT(*) AS headcount
FROM employees
GROUP BY department_id
HAVING COUNT(*) >= 2;

-- WHERE first removes individual rows. Compare the Engineering count.
SELECT department_id, COUNT(*) AS headcount
FROM employees
WHERE salary >= 35000
GROUP BY department_id
HAVING COUNT(*) >= 2;
