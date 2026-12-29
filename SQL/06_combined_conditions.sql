SELECT name, salary, department_id
FROM employees
WHERE (department_id = 3 OR department_id = 4)
AND salary >= 55000;