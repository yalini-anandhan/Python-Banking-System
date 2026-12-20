
from abc import ABC, abstractmethod
from transactions import Transaction


class Account(ABC):

    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.__balance = balance
        self.transactions = []

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.__balance += amount

        transaction = Transaction("Deposit", amount)
        self.transactions.append(transaction)

        print("Amount deposited successfully!")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.__balance:
            raise ValueError("Insufficient balance.")

        self.__balance -= amount

        transaction = Transaction("Withdrawal", amount)
        self.transactions.append(transaction)

        print("Amount withdrawn successfully!")

    @abstractmethod
    def display_account_type(self):
        pass

    def show_details(self):
        print("\nAccount Number:", self.account_number)
        print("Account Holder:", self.name)
        print("Account Type:", self.display_account_type())
        print("Available Balance: Rs.", self.__balance)

    def show_transactions(self):
        print("\n--- Transaction History ---")

        if not self.transactions:
            print("No transactions found.")
            return

        for transaction in self.transactions:
            transaction.display_transaction()


class SavingsAccount(Account):

    def display_account_type(self):
        return "Savings Account"


class CurrentAccount(Account):

    def display_account_type(self):
        return "Current Account"

