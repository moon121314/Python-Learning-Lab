SELECT d.name AS department_name,
COUNT(*) AS total_employees,
SUM(e.salary) AS total_salary
FROM employees AS e
JOIN departments AS d ON e.department_id = d.department_id
GROUP BY d.name
ORDER BY total_salary DESC;