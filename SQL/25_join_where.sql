SELECT e.name AS employee_name,
       e.salary,
       d.name AS department_name
FROM employees AS e
INNER JOIN departments AS d
ON e.department_id = d.department_id
WHERE d.name = 'Engineering' AND e.salary >= 35000
ORDER BY e.salary DESC;