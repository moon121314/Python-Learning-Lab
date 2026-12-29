
SELECT COUNT(*) AS total_employee,
SUM(salary) AS total_salary
FROM employees
WHERE department_id = 1;
