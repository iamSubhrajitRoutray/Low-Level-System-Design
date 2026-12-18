
class PaymentProcessor:
    
    def pay(self, payment_method: str, amount: int):
        
        if payment_method == "UPI":
            
            print(f"\nStarting UPI transaction of Rs {amount}\n")
            print("UPI transaction successful.\n")
        
        elif payment_method == "Credit Card":
            
            print(f"\nStarting Credit Card transaction of Rs {amount}\n")
            print("UPI transaction successful.\n")
            
        elif payment_method == "Net Banking":
            
            print(f"\nStarting Net Banking transaction of Rs {amount}\n")
            print("UPI transaction is successful.\n")
    

transact = PaymentProcessor()

transact.pay("UPI", 4000)