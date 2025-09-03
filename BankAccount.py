class BankAccount:
    def __init__(self, account_number, account_holder_name, initial_balance=0.0):
        if not account_holder_name or not isinstance(account_holder_name, str):
            raise ValueError("Account holder name is required.")
        if not isinstance(account_number, int):
            raise ValueError("Account number must be an integer.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.account_number = account_number
        self.account_holder_name = account_holder_name
        self.balance = float(initial_balance)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be a positive number.")
        
        self.balance += amount
        return f"Deposited ${amount:.2f}. New balance is ${self.balance:.2f}."

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be a positive number.")
        
        if amount > self.balance:
            return "Withdrawal failed: Insufficient funds."
        
        self.balance -= amount
        return f"Withdrew ${amount:.2f}. New balance is ${self.balance:.2f}."

    def get_balance(self):
        return self.balance

    def get_account_info(self):
        return (
            f"--- Account Information ---\n"
            f"  Holder: {self.account_holder_name}\n"
            f"  Account #: {self.account_number}\n"
            f"  Balance: ${self.balance:.2f}"
        )