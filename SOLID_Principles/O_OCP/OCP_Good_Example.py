from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    
    @abstractmethod
    def pay(self, amount: int):
        pass
    

class UPI(PaymentMethod):
    
    def pay(self, amount: int):
        
        print(f"\nPaying through UPI of Rs {amount}")
        print("\n...Processing Payment...\n")
        print(f"Payment of Rs {amount} via UPI is successful!\n")
        
        
class DebitCard(PaymentMethod):
    
    def pay(self, amount: int):
        
        print(f"\nPaying through Debit Card of Rs {amount}")
        print("\n...Processing Payment...\n")
        print(f"Payment of Rs {amount} via Debit Card is successful!\n")
        
        
class CreditCard(PaymentMethod):
    
    def pay(self, amount: int):
        
        print(f"\nPaying through Credit Card of Rs {amount}")
        print("\n...Processing Payment...\n")
        print(f"Payment of Rs {amount} via Credit Card is successful!\n")
        
        
class PayPal(PaymentMethod):
    
    def pay(self, amount: int):
        
        print(f"\nPaying through PayPal of Rs {amount}")
        print("\n...Processing Payment...\n")
        print(f"Payment of Rs {amount} via PayPal is successful.\n")


class Payment_Processor:
    
    def process_payment(self, payment_via: PaymentMethod, amount: int):

        payment_via.pay(amount)



upi = UPI()
debit = DebitCard()
credit = CreditCard()

payment = Payment_Processor()

payment.process_payment(debit, 4000)

        
        