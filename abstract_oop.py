from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class Cash(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Cash!")

class Gcash(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Gcash!")

class Card(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Card!")

cash1 = Cash()
gcash1 = Gcash()
card1 = Card()

payment = [cash1, gcash1, card1]
amount = [500, 1000, 1500]

for payments, amounts in zip(payment, amount):
    payments.pay(amounts)

