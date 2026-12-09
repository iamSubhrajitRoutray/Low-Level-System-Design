'''ENCAPSULATION

Encapsulation is about protecting the internal data of a class.
You control what the outside world can see and what it cannot.
This prevents accidental modification of important data.

• Data and methods that operate on that data are bundled together inside a class
• Sensitive data is marked private so it can't be accessed directly from outside
• Access is given through controlled methods called getters and setters
• Makes code more secure and predictable

• Real life example:
ATM machine you can check balance and withdraw, but you can't access the bank's internal system directly'''



class Bank:
    
    def __init__(self, name: str, balance: int):
        
        self.name = name
        self.balance = balance
        
    def deposit(self, amount: int):
        
        self.balance += amount
        print(f"\nAmount deposited {amount}; current balance: {self.balance}\n")
        
    def withdraw(self, amount: int):
        
        if amount > self.balance:
            print("\nNot sufficient balance in your account!\n")
        
        else:
            self.balance -= amount
            print(f"\nAmount withdrawn: {amount}; current balance: {self.balance}\n")
    
    
    
# Test Run:
 
acc = Bank("SBI", 4000)

acc.deposit(500)

acc.withdraw(4000)

acc.withdraw(4000)
