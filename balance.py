def account_balance():
    print("=== Account Balance Manager ===")
    
    balance = 0.0
    
    while True:
        print(f"\nCurrent Balance: Rs. {balance:,.2f}")
        print("\nOptions:")
        print("1. Deposit money")
        print("2. Withdraw money")
        print("3. Check balance")
        print("4. Exit")
        
        try:
            choice = input("\nEnter your choice (1-4): ")
            
            if choice == '1':
                amount = float(input("Enter deposit amount: Rs. "))
                if amount > 0:
                    balance += amount
                    print(f"Deposited Rs. {amount:,.2f}")
                    print(f"New balance: Rs. {balance:,.2f}")
                else:
                    print("Deposit amount must be positive!")
            
            elif choice == '2':
                amount = float(input("Enter withdrawal amount: Rs. "))
                if amount > 0:
                    if amount <= balance:
                        balance -= amount
                        print(f"Withdrew Rs. {amount:,.2f}")
                        print(f"New balance: Rs. {balance:,.2f}")
                    else:
                        print("Insufficient funds!")
                else:
                    print("Withdrawal amount must be positive!")
            
            elif choice == '3':
                print(f"Your current balance is: Rs. {balance:,.2f}")
            
            elif choice == '4':
                print(f"Final balance: Rs. {balance:,.2f}")
                print("Thank you for using Account Balance Manager!")
                break
            
            else:
                print("Invalid choice! Please enter 1-4.")
        
        except ValueError:
            print("Invalid input! Please enter a valid number.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    account_balance()