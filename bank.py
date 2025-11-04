
class Account:
    def __init__(self,name,password,email):
        self.name = name
        self.password = password
        self.email = email
        self.balance = 0
        self.transaction = []
        
    # method to deposit the amount
        
    def deposit(self):
        try:
            amount = float(input("Enter amount to deposit -> "))
            if amount > 0:
                self.balance += amount
                self.transaction.append(f"Deposited ${amount}")
                print("Deposit successful !")
            else:
                print("Amount must be greater than 0.")
        except:
            print("Invalid input. Please enter a number.")
            

    # method to withdraw the amount
    
    def withdraw(self):
        try:
            amount = float(input("Enter amount to withdraw -> "))
            if amount <= 0:
                print("Amount must be greater than 0.")
            elif amount > self.balance:
                print("Not enough balance.")
            else:
                self.balance -= amount
                self.transaction.append(f"withdraw ${amount}")
                print("Withdrawal successful.")
        except:
            print("Invalid input. Please enter a number.")
            
    # method to transfer the amount
    
    def transfer(self,bank):
        receiver_name = input("Enter a receiver name -> ")
        
        if receiver_name not in bank.accounts:
            print("No receiver found !")
            return
        
        try:
            amount = float(input("Enter amount to transfer: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
            elif amount > self.balance:
                print("Not enough balance.")
            
            else:
                receiver = bank.accounts[receiver_name]
                self.balance -= amount
                receiver.balance += amount
                self.transaction.append(f"Transferred ${amount} to {receiver.name}")
                receiver.transaction.append(f"Received ${amount} from {self.name}")
                print("Transfer successful.")
        except:
            print("Invalid input. Please enter a number.")
            
    
    def view_transactions(self):
        if not self.transaction:
            print("No transactions yet.")
        else:
            print("Transaction History:")
            for t in self.transaction:
                print(t)
                
    
class Bank:
    def __init__(self):
        self.accounts = {}
        
    # method to create a new user
    
    def create_account(self):
        
        name = input("Enter a username -> ")
        if name in self.accounts:
            print("username already exists ! ")
            return
            
        email = input("Enter a email -> ")
        password = input("Enter a password -> ")
        
        new_account = Account(name, password, email)
        self.accounts[name] = new_account
        
        print("Account created successfully !")
        print(f"Username: {new_account.name}")
        print(f"Email: {new_account.email}")
        print(f"Balance: ${new_account.balance}")
        
    # method to login the existing user
        
    def login(self):
        
        name = input("Enter username: ")
        password = input("Enter password: ")
        
        if name in self.accounts and self.accounts[name].password == password:
            print("Login successful!")
            return self.accounts[name]
        else:
            print("Invalid username or password.")
            
bank = Bank()

while True:
        print("\n===== DCKAP Bank =====")
        print("1. Login")
        print("2. Signup")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            account = bank.login()
            if account:
                while True:
                    print(f"\nWelcome {account.name}")
                    print("1. Check Balance")
                    print("2. Deposit")
                    print("3. Withdraw")
                    print("4. Transfer")
                    print("5. Transaction History")
                    print("6. Logout")
                    user_choice = input("Choose an option: ")

                    if user_choice == "1":
                        print(f"Balance: ${account.balance}")

                    elif user_choice == "2":
                        account.deposit()

                    elif user_choice == "3":
                        account.withdraw()

                    elif user_choice == "4":
                        account.transfer(bank)

                    elif user_choice == "5":
                        account.view_transactions()

                    elif user_choice == "6":
                        print("Logged out.")
                        break

                    else:
                        print("Invalid option. Try again.")

        elif choice == "2":
            bank.create_account()

        elif choice == "3":
            print("Going away from Bank !")
            break

        else:
            print("Invalid option. Try again.")
