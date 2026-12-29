BEGIN;

CREATE TABLE IF NOT EXISTS departments (
    department_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS employees (
    employee_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    salary NUMERIC(10, 2) NOT NULL,
    department_id INT REFERENCES departments(department_id)
);

LOCK TABLE departments, employees IN SHARE ROW EXCLUSIVE MODE;

-- Keep the identity sequence in step by letting PostgreSQL allocate IDs.
DO $$
DECLARE
    team RECORD;
    actual_id INT;
BEGIN
    FOR team IN SELECT * FROM (VALUES
        (1, 'Engineering'), (2, 'Finance'),
        (3, 'Human Resources'), (4, 'Machine Learning')
    ) AS expected(id, name) ORDER BY id LOOP
        SELECT department_id INTO actual_id FROM departments WHERE name = team.name;
        IF NOT FOUND THEN
            INSERT INTO departments (name) VALUES (team.name)
            RETURNING department_id INTO actual_id;
        END IF;
        IF actual_id <> team.id THEN
            RAISE EXCEPTION 'Unexpected ID for %. Check department mapping.', team.name;
        END IF;
    END LOOP;
END $$;

INSERT INTO employees (name, salary, department_id)
SELECT seed.name, seed.salary, seed.department_id FROM (VALUES
    (1, 'Sohel', 45000, 1),
    (2, 'Rahim', 35000, 1),
    (3, 'Karim', 55000, 2),
    (4, 'Nusrat', 40000, 3),
    (5, 'Sadia', 65000, 4),
    (6, 'Fahim', 75000, 4),
    (7, 'Tanvir', 30000, 1),
    (8, 'Ayesha', 50000, 2)
) AS seed(position_id, name, salary, department_id)
WHERE NOT EXISTS (
    SELECT 1 FROM employees e WHERE e.name = seed.name
) ORDER BY seed.position_id;

COMMIT;
