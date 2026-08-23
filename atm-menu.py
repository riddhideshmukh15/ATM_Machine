balance = 1000

print("===== WELCOME TO ATM =====")

# Create PIN
pin = input("Create your 4-digit PIN: ")

# Login
entered_pin = input("Enter your PIN to login: ")

if entered_pin == pin:
    print("Login successful!")

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print(f"Your current balance is ₹{balance}")

        elif choice == "2":
            amount = float(input("Enter amount to deposit: ₹"))

            if amount > 0:
                balance += amount
                print(f"New balance: ₹{balance}")
            else:
                print("Please enter a valid amount.")

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: ₹"))

            if amount <= 0:
                print("Please enter a valid amount.")
            elif amount > balance:
                print("Insufficient balance.")
            else:
                balance -= amount
                print(f"Remaining balance: ₹{balance}")

        elif choice == "4":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice! Please enter 1 to 4.")

else:
    print("Incorrect PIN!")
    print("Access denied.")