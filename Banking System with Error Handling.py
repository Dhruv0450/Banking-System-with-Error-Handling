
class InsufficientBalanceError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


class BankAccount:

    def __init__(self, name, initial_balance=0):
        self.name = name
        self.balance = initial_balance
        self.transactions = []

        self.transactions.append(
            f"Account created with Rs. {initial_balance:.2f}"
        )

    def deposit(self, amount):

        if amount <= 0:
            raise InvalidAmountError(
                "Deposit amount must be greater than zero."
            )

        self.balance += amount

        self.transactions.append(
            f"Deposited Rs. {amount:.2f}"
        )

        print("Money deposited successfully!")

    def withdraw(self, amount):

        if amount <= 0:
            raise InvalidAmountError(
                "Withdrawal amount must be greater than zero."
            )

        if amount > self.balance:
            raise InsufficientBalanceError(
                "Insufficient bank balance!"
            )

        self.balance -= amount

        self.transactions.append(
            f"Withdrawn Rs. {amount:.2f}"
        )

        print("Money withdrawn successfully!")

    def check_balance(self):

        print("\nAccount Holder:", self.name)
        print("Available Balance: Rs.", round(self.balance, 2))

    def show_transactions(self):

        print("\n===== TRANSACTION HISTORY =====")

        if not self.transactions:
            print("No transactions available.")
            return

        for index, transaction in enumerate(
            self.transactions, start=1
        ):
            print(index, ".", transaction)


def get_amount():

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            raise InvalidAmountError(
                "Amount must be greater than zero."
            )

        return amount

    except ValueError:
        print("Invalid input! Enter a numeric amount.")
        return None

    except InvalidAmountError as error:
        print("Error:", error)
        return None


def main():

    print("===== WELCOME TO PYTHON BANK =====")

    name = input("Enter account holder name: ").strip()

    if not name:
        print("Account holder name cannot be empty.")
        return

    account = BankAccount(name)

    while True:

        print("\n========== BANK MENU ==========")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                amount = get_amount()

                if amount is not None:
                    account.deposit(amount)

            elif choice == "2":

                amount = get_amount()

                if amount is not None:
                    account.withdraw(amount)

            elif choice == "3":

                account.check_balance()

            elif choice == "4":

                account.show_transactions()

            elif choice == "5":

                print("Thank you for using Python Bank!")
                break

            else:
                print("Invalid choice! Select 1 to 5.")

        except InsufficientBalanceError as error:

            print("Bank Error:", error)

        except InvalidAmountError as error:

            print("Transaction Error:", error)

        except Exception as error:

            print("Unexpected error:", error)

        finally:
            print("\nThank you for banking with us.")


if __name__ == "__main__":
    main()
