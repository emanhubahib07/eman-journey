from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, account_name, account_number, balance):
        self.account_name = account_name
        self.account_number = account_number
        self.__balance = balance
    #getters
    def get_balance(self):
        return self.__balance
    #setter
    def update_balance(self, new_balance):
        if new_balance >= 0:
            self.__balance = new_balance
            print("Balance Updated Succesfully!")
        else:
            print("Invalid Balance!")

    @abstractmethod
    def deposit(self,amount):
        pass
    @abstractmethod
    def withdraw(self, amount):
        pass

class SavingsAccount(BankAccount):
    def deposit(self, amount):
        if amount > 0:
            new_balance = amount + self.get_balance()
            self.update_balance(new_balance)
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.get_balance():
            new_balance = self.get_balance() - amount
            self.update_balance(new_balance)
            print("Withdrawal successful!")
        else:
            print("Invalid amount or Insufficient balance!")

class CheckingAccount(BankAccount):
    def deposit(self, amount):
        if amount > 0:
            new_balance = amount + self.get_balance()
            self.update_balance(new_balance)
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.get_balance():
            new_balance = self.get_balance() - amount
            self.update_balance(new_balance)
            print("Withdraw sucessful!")
        else:
            print("Invalid!")

account1 = SavingsAccount("Emman", "001", 5000)
account2 = CheckingAccount("John", "002", 5000)

accounts = [account1, account2]
for account in accounts:
    account.deposit(5000)


print(account1.account_name)
print(account2.account_name)
print(account1.account_number)
print(account2.account_number)
print(account1.get_balance())
print(account2.get_balance())

print("Balance:", account1.get_balance())
print("Balance:", account2.get_balance())

print("Balance:", account1.get_balance())
print("Balance:", account2.get_balance())
            
