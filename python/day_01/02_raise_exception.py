def validate_salary(salary):
    if salary < 0:
        raise ValueError("Salary cannot be negative")
    
    return salary

try:
    print(validate_salary(-5000))

except ValueError as e:
    print(e)