SELECT d.name AS department_name,
       COUNT(*) AS total_employees,
       AVG(e.salary) AS average_salary
FROM employees AS e
INNER JOIN departments AS d
ON e.department_id = d.department_id
GROUP BY d.name
ORDER BY average_salary DESC;