# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, holder_name, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # Protected attribute
        self.holder_name = holder_name
        self.__balance = float(opening_balance)  # Private attribute
        self.transaction_history = [("Opening balance", self.__balance)]
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.transaction_history.append(("Deposit", amount))
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print("Transaction declined: insufficient balance (overdraft protection).")
            return False
        self.__balance -= amount
        self.transaction_history.append(("Withdrawal", amount))
        return True

    def transfer(self, other_account, amount):
        if other_account is self:
            print("Cannot transfer to the same account.")
            return False
        if self.withdraw(amount):
            other_account.deposit(amount)
            self.transaction_history.append(("Transfer to " + other_account._account_number, amount))
            other_account.transaction_history.append(("Transfer from " + self._account_number, amount))
            return True
        return False

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"Account: {self._account_number} | Holder: {self.holder_name} | "
              f"Balance: Rs. {self.__balance:.2f}")

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and 6 <= len(account_number) <= 12


def main():
    accounts = {}
    while True:
        print("\n--- BANKING APPLICATION ---")
        print("1. Create account  2. Deposit  3. Withdraw")
        print("4. Transfer        5. View accounts  6. Transaction history")
        print("7. Update interest rate  0. Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                number = input("Account number (6-12 digits): ").strip()
                name = input("Account holder name: ").strip()
                balance = float(input("Opening balance: "))
                if number in accounts:
                    print("Account already exists.")
                else:
                    accounts[number] = BankAccount(number, name, balance)
                    print("Account created.")
            elif choice in {"2", "3"}:
                number = input("Account number: ").strip()
                if number not in accounts:
                    print("Account not found.")
                    continue
                amount = float(input("Amount: "))
                if choice == "2":
                    accounts[number].deposit(amount)
                else:
                    accounts[number].withdraw(amount)
            elif choice == "4":
                sender = input("Sender account number: ").strip()
                receiver = input("Receiver account number: ").strip()
                amount = float(input("Amount to transfer: "))
                if sender not in accounts or receiver not in accounts:
                    print("Both accounts must exist.")
                else:
                    accounts[sender].transfer(accounts[receiver], amount)
            elif choice == "5":
                for account in accounts.values():
                    account.display()
                print("Total accounts:", BankAccount.total_accounts)
                print("Current interest rate:", BankAccount.interest_rate * 100, "%")
            elif choice == "6":
                number = input("Account number: ").strip()
                if number in accounts:
                    for transaction in accounts[number].transaction_history:
                        print(transaction)
                else:
                    print("Account not found.")
            elif choice == "7":
                rate = float(input("New annual interest rate (e.g. 0.05): "))
                BankAccount.update_interest_rate(rate)
                print("Interest rate updated.")
            elif choice == "0":
                print("Thank you for using the banking application.")
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)


if __name__ == "__main__":
    main()
