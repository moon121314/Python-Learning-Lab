BEGIN;

CREATE TABLE departments (
    department_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE employees (
    employee_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    salary NUMERIC(10, 2) NOT NULL,
    department_id INT REFERENCES departments(department_id)
);

INSERT INTO departments (name)
VALUES
    ('Engineering'),
    ('Finance'),
    ('Human Resources'),
    ('Machine Learning');

INSERT INTO employees (name, salary, department_id)
VALUES
    ('Sohel', 45000, 1),
    ('Rahim', 35000, 1),
    ('Karim', 55000, 2),
    ('Nusrat', 40000, 3),
    ('Sadia', 65000, 4),
    ('Fahim', 75000, 4),
    ('Tanvir', 30000, 1),
    ('Ayesha', 50000, 2);

COMMIT;