    
class User:
    
    def __init__(self, name: str, age: int, email: str):
        
        self.name = name
        self.age = age
        self.email = email
    
    def get_user_info(self):
        
        print(f"\nI am {self.name} and my age is {self.age}\n")
    
    def is_adult(self):
            
        return self.age > 18
    
    def save_to_database(self):
        
        print(f"\n{self.name} is gettting saved to database.\n")
        
    def del_from_database(self):
        
        print(f"\n{self.name} is gettting deleted from the database.\n")
        

        