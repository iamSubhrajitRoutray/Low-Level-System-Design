
from Withdrawable_Account import WithdrawableAccount

class SavingsAccount(WithdrawableAccount):
    
    def __init__(self, balance: int):
        super().__init__(balance)
        
    def deposit(self, amount: int):
        
        self.balance += amount
        print(f"\nAmount of Rs {amount} credited; Current Balance: Rs {self.balance}\n") 

    def withdraw(self, amount: int):
        self.balance -= amount
        print(f"\nAmount of Rs {amount} debited; Current Balance: Rs {self.balance}\n")
    
    