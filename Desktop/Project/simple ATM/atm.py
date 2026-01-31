class ATM:
    def __init__(self, initial_balance=1000):
        self.balance = initial_balance
    
    def check_balance(self):
        return self.balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return True
        return False


def main():
    atm = ATM()
    
    while True:
        print("\n===== ATM System =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            print(f"Current Balance: ${atm.check_balance()}")
        
        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            if atm.deposit(amount):
                print(f"Successfully deposited ${amount}")
                print(f"New Balance: ${atm.check_balance()}")
            else:
                print("Invalid amount. Please enter a positive number.")
        
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if atm.withdraw(amount):
                print(f"Successfully withdrew ${amount}")
                print(f"New Balance: ${atm.check_balance()}")
            else:
                print("Insufficient funds or invalid amount.")
        
        elif choice == "4":
            print("Thank you for using the ATM. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
