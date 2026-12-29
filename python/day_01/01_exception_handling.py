def convert_to_integer(value):
    try:
        value = int(value)
        return value
    except ValueError:
        return "invalid number"
    
print(convert_to_integer("100"))
print(convert_to_integer("hello"))