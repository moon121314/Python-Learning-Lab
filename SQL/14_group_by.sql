SELECT department_id, COUNT(*) AS headcount, SUM(salary) AS payroll
FROM employees
GROUP BY department_id
ORDER BY department_id;
