
from abc import ABC, abstractmethod

class BankAccount(ABC):
    
    def __init__(self, balance: int):
        self.balance = balance
    
    @abstractmethod
    def withdraw(self, amount: int):
        pass
    
    @abstractmethod
    def deposit(self, amount: int):
        pass
    
    

class SavingsAccount(BankAccount):
    
    def __init__(self, balance: int):
        super().__init__(balance)

        
    def withdraw(self, amount: int):
        
        if (self.balance < amount):
    
            print("\nCannot withdraw due to low balance!\n")

        else:

            self.balance -= amount
    
            print(f"\nAmount of {amount} debited from your account; remaining balance: {self.balance}\n")


    def deposit(self, amount: int):
        
        self.balance += amount
    
        print(f"\nAmount of {amount} credited to your account; new balance: {self.balance}\n")
        


class FixedDepositAccount(BankAccount):
    
    def __init__(self, balance: int):
        super().__init__(balance)
    
        
    def deposit(self, amount: int):
    
        self.balance += amount
    
        print(f"\nAmount of {amount} credited from your account; new balance: {self.balance}\n")
    
        
    def withdraw(self, amount: int):
    
        raise Exception("Cannot withdraw from a FD Account\n")
    


# Test Run:

s = SavingsAccount(4000)

s.deposit(500)

s.withdraw(2000)
