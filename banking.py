"""
Bank Account Simulation

Task:
- Manage simple bank accounts.
- Store accounts in dictionary { "account_number": {"name": str, "balance": float} }
- Deposit, withdraw, transfer between accounts.
- Use *args for batch deposits/withdrawals.
- Use **kwargs for flexible account creation (e.g., overdraft_limit).

// NOT FOR THIS TASK
Future OOP Extension:
- BankAccount class with methods deposit(), withdraw(), transfer().
- Bank class to manage all accounts.
"""

accounts = {}

def start():
    while True:
        print("""
            1. Create Account
            2. Deposit
            3. Withdrawal
            4. Transfer
            5. Exit
        """)
        choice = int(input("Enter a choice: "))
        start_functions(choice)

def start_functions(choice):
    if choice == 1:
        account_number = input("Enter account number (10 digits): ").strip()
        name = input("Enter account name: ").strip().lower()
        gender = input("Enter Your Gender Male(M) or Female(F): ").strip().lower()
        balance = float(input("Enter Opening balance: "))
        create_account(account_number, name, gender=gender, balance=balance)
        

def create_account(account_number, name, **kwargs):
    """Create an account with optional features like overdraft_limit."""
    if account_number in accounts:
        print(f"User with account number {account_number} already exists!")
    else:
        if len(account_number) == 10:
            if len(name.strip()) > 2:
                if gender == "m" or gender == "f" or gender == "male" or gender == "female":
                    accounts[account_number] = {
                        "name":name,
                        "gender": gender,
                        "balance": balance
                    }
                else:
                    print("Invalid Input: Choose M or F.")
            else:
                print("Name field must ne more than two characters long!")      
        else:
            print("Account number must be exactly ten digits!")

def deposit(account_number, amount):
    """Deposit money into account.
        return "Account not found!" (if account does not exists)
        return Deposited {amount} into {accounts name}'s account. if account exists
    """
    pass

def withdraw(account_number, amount):
    """Withdraw money if balance is sufficient. else: insufficient funds"""
    pass

def transfer(from_acc, to_acc, amount):
    """Transfer money between accounts. if funds is sufficient"""
    pass

start()