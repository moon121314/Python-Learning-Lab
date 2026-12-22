from dataclasses import dataclass

@dataclass

class Product:
    name : str
    price : int
    
    
p1 = Product("Laptop", 50000)
p2 = Product("Laptop", 50000)
p3 = Product("Laptop", 50000)


print(p1 == p1)
print(p1 == p3)
print(p1 is p2)