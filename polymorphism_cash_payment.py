class CashPaymemt:
    def pay(self):
        print("Paid 500 Cash!")

class GcashPaymemt:
    def pay(self):
        print("Paid 500 Cash!")

class CardhPaymemt:
    def pay(self):
        print("Paid 500 Cash!")

    

payment1 = CashPaymemt()

payment2 = GcashPaymemt()
payment3 = CardhPaymemt()

payment = [payment1, payment2, payment3]

for payments in payment:
    payments.pay()
        

        

        
