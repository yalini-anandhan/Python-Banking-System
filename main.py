
from bank import Bank


def display_menu():

    print("\n================================")
    print("      PYTHON BANKING SYSTEM")
    print("================================")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. View Account Details")
    print("6. View Transaction History")
    print("7. View All Accounts")
    print("8. Exit")


def main():

    bank = Bank("ABC Bank")

    while True:

        display_menu()

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                account_number = input("Enter Account Number: ")
                name = input("Enter Account Holder Name: ")

                print("\nSelect Account Type:")
                print("1. Savings Account")
                print("2. Current Account")

                account_type = input("Enter your choice: ")

                balance = float(input("Enter Initial Balance: "))

                bank.create_account(
                    account_number,
                    name,
                    account_type,
                    balance
                )

            elif choice == "2":

                account_number = input("Enter Account Number: ")
                account = bank.find_account(account_number)

                if account:
                    amount = float(input("Enter Deposit Amount: "))
                    account.deposit(amount)
                else:
                    print("Account not found.")

            elif choice == "3":

                account_number = input("Enter Account Number: ")
                account = bank.find_account(account_number)

                if account:
                    amount = float(input("Enter Withdrawal Amount: "))
                    account.withdraw(amount)
                else:
                    print("Account not found.")

            elif choice == "4":

                account_number = input("Enter Account Number: ")
                account = bank.find_account(account_number)

                if account:
                    print("Available Balance: Rs.", account.balance)
                else:
                    print("Account not found.")

            elif choice == "5":

                account_number = input("Enter Account Number: ")
                account = bank.find_account(account_number)

                if account:
                    account.show_details()
                else:
                    print("Account not found.")

            elif choice == "6":

                account_number = input("Enter Account Number: ")
                account = bank.find_account(account_number)

                if account:
                    account.show_transactions()
                else:
                    print("Account not found.")

            elif choice == "7":

                bank.display_all_accounts()

            elif choice == "8":

                print("Thank you for using ABC Bank!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Error:", error)

        except Exception as error:
            print("Something went wrong:", error)


if __name__ == "__main__":
    main()
