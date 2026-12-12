from enum import Enum


class USER:
    
    def __init__(self, name: str, age: int, email: str):
        
        self.name = name
        self.age = age
        self.email = email
    
    def get_user_info(self):
        
        print(f"\nI am {self.name} and my age is {self.age}\n")

    def is_adult(self):
            
        return self.age > 18
    

    