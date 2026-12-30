SELECT department_id,
       COUNT(*) AS total_employees
FROM employees
WHERE salary >= 40000
GROUP BY department_id
HAVING COUNT(*) >= 2
ORDER BY department_id;