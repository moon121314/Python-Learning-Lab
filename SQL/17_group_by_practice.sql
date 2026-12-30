SELECT department_id,
       COUNT(*) AS total_employee,
       MAX(salary) AS highest_salary,
       MIN(salary) AS minimum_salary,
       AVG(salary) AS average_salary
FROM employees
GROUP BY department_id
ORDER BY department_id;