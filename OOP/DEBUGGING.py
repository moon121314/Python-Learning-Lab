class User:

    def __init__(self,number):
        self.number = number
        
    def __str__(self) -> str:
        return str(self.number)


user = User(100)

print(user)