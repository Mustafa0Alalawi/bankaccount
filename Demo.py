from BankAccount import BankAccount

def run_demo():
    print("--- Creating a new bank account ---")
    try:
        account = BankAccount(1011121314, "Alice Wonderland", 500.00)
        print("Account created successfully.")
        print(account.get_account_info())
    except ValueError as e:
        print(f"Error creating account: {e}")
        return

    print("\n--- Performing valid transactions ---")
    try:
        account.deposit(150.75)
        print(f"Current Balance: {account.get_balance():.2f}")
        
        account.withdraw(50.25)
        print(f"Current Balance: {account.get_balance():.2f}")
    except ValueError as e:
        print(f"Transaction error: {e}")

    print("\n--- Testing error handling ---")
    

    print("\nAttempting to withdraw more than the balance (700.00):")
    try:
        account.withdraw(700.00)
    except ValueError as e:
        print(f"Error: {e}")
    print(f"Balance remains: {account.get_balance():.2f}")


    print("\nAttempting to deposit a negative amount (-50.00):")
    try:
        account.deposit(-50.00)
    except ValueError as e:
        print(f"Error: {e}")
    print(f"Balance remains: {account.get_balance():.2f}")


    print("\nAttempting to create an account with an invalid name:")
    try:
        invalid_account = BankAccount(98765, "   ", 100.00)
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_demo()