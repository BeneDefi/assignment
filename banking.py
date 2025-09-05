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
    elif choice == 2:
        account_number = input("Enter account number you wish to deposit into: ").strip()
        amount = float(input("Enter amount to be depsited: "))
        deposit(account_number, amount)
    elif choice == 3:
        account_number = input("Enter Account Number to withdraw from: ").strip()
        amount = float(input("Enter amount to withdraw: "))
        withdraw(account_number, amount)
    elif choice == 4:
        from_acc = input("Enter Your Account number: ").strip()
        to_acc = input("Enter Recipients account number: ").strip()
        amount = float(input("Enter amount to transfer: "))
        transfer(from_acc, to_acc, amount)
    elif choice == 5:
        terminate_session()
    else:
        print("Error: Invalid Choice. \n Choose from 1-5.")

        

def create_account(account_number, name, **kwargs):
    balance = kwargs['balance']
    gender = kwargs['gender']
    """Create an account with optional features like overdraft_limit."""
    if account_number in accounts:
        print(f"User with account number {account_number} already exists!")
    else:
        if len(account_number) == 10:
            if len(name.strip()) > 2:
                if gender == "m" or gender == "f" or gender == "male" or gender == "female":
                    if balance >= 1  
                        accounts[account_number] = {
                            "name":name,
                            "gender": gender,
                            "balance": balance
                        }
                    else:
                        print("Amount must be positive.")
                else:
                    print("Invalid Input: Choose M or F.")
            else:
                print("Name field must ne more than two characters long!")      
        else:
            print("Account number must be exactly ten digits!")
        print(f"✅ Account created successfully for {name.title()} (#{account_number})!")
        print("Account details:", accounts)

def deposit(account_number, amount):
    """Deposit money into account.
        return "Account not found!" (if account does not exists)
        return Deposited {amount} into {accounts name}'s account. if account exists
    """
    if account_number in accounts:
        if amount >= 
        accounts[account_number]['balance'] += amount
        print(f"Deposited {amount} into {accounts[account_number]['name']}'s account successfully!")
        print(f"Available balance: {accounts[account_number]['balance']}")
    else:
        print("Account not found")

def withdraw(account_number, amount):
    """Withdraw money if balance is sufficient. else: insufficient funds"""
    if account_number in accounts:
        if amount <= accounts[account_number]['balance']:
            accounts[account_number]['balance'] -= amount
            print(f"Withdrew {amount} from {accounts[account_number]['name']}'s account successfully!")
            print(f"Available balance: {accounts[account_number]['balance']}")
        else:
            print("Insufficent funds!")
    else:
        print("Account not found!")

def transfer(from_acc, to_acc, amount):
    """Transfer money between accounts. if funds is sufficient"""
    if from_acc in accounts:
        if amount <= accounts[from_acc]['balance']:
            accounts[from_acc]['balance'] -= amount
            if to_acc in accounts:
                accounts[to_acc]['balance'] += amount
                print(f"Transferred {amount} from {accounts[from_acc]['name']}'s account to {accounts[to_acc]['name']}'s account successfully!")
                print(f"Sender's new balance: {accounts[from_acc]['balance']}")
                print(f"Recipient's new balance: {accounts[to_acc]['balance']}")
            else:
                print("Recipient's account not found!")
        else:
            print("Insufficient Funds!")
    else:
        print("Sender's account not found!")

def terminate_session():
    print("Terminating session...!!!")
    exit()

start()