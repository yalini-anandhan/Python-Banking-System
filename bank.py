
from account import SavingsAccount, CurrentAccount


class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}

    def create_account(self, account_number, name, account_type, balance=0):

        if account_number in self.accounts:
            print("Account number already exists!")
            return

        if balance < 0:
            print("Initial balance cannot be negative.")
            return

        if account_type == "1":
            account = SavingsAccount(account_number, name, balance)

        elif account_type == "2":
            account = CurrentAccount(account_number, name, balance)

        else:
            print("Invalid account type.")
            return

        self.accounts[account_number] = account

        print("Account created successfully!")

    def find_account(self, account_number):
        return self.accounts.get(account_number)

    def display_all_accounts(self):

        if not self.accounts:
            print("No accounts available.")
            return

        for account in self.accounts.values():
            account.show_details()
