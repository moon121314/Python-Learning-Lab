SELECT department_id,
COUNT(*) AS total_employees,
SUM(salary) AS total_salary
FROM employees
GROUP BY department_id
ORDER BY department_id;
