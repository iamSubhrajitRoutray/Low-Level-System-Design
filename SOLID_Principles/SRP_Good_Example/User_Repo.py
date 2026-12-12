
from User import USER

class UserRepository:
    
    def __init__(self, user: str, db: str, password: str) :
        
        self.user = user
        self.db = db
        self.password = password
        
    
    def save_to_database(self, user: "USER"):
        
        print(f"{user.name} is getting saved to the database...\n")
        
    def del_from_database(self, user: "USER"):
        
        print(f"\n...{user.name} is getting deleted from the database\n")