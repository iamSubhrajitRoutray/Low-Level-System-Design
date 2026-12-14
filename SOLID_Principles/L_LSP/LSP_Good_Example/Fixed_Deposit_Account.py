from Bank_Account import Account

class FixedDepositAccount(Account):
    
    def __init__(self, balance: int):
        super().__init__(balance)
    
    
    def deposit(self, amount: int):
        self.balance += amount
        print(f"\nAmount of Rs {amount} deposited to your FD Account. Current Balance: Rs {self.balance}\n")