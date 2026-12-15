
balance = 1000

print("===== WELCOME TO ATM =====")


while True:
    pin = input("Create your 4-digit PIN: ")

    if len(pin) == 4 and pin.isdigit():
        break
    else:
        print("Invalid PIN! Enter exactly 4 digits.")


attempts = 3
logged_in = False

while attempts > 0:
    entered_pin = input("Enter your PIN to login: ")

    if entered_pin == pin:
        print("Login successful!")
        logged_in = True
        break
    else:
        attempts -= 1
        print("Incorrect PIN!")

        if attempts > 0:
            print(f"You have {attempts} attempts remaining.")
        else:
            print("Too many incorrect attempts!")
            print("Access denied.")

if logged_in:

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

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
            old_pin = input("Enter your current PIN: ")

            if old_pin == pin:
                new_pin = input("Enter your new 4-digit PIN: ")
                confirm_pin = input("Confirm your new PIN: ")

                if len(new_pin) == 4 and new_pin.isdigit():
                    if new_pin == confirm_pin:
                        pin = new_pin
                        print("PIN changed successfully!")
                    else:
                        print("New PINs do not match.")
                else:
                    print("PIN must be exactly 4 digits.")

            else:
                print("Incorrect current PIN.")

        elif choice == "5":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice! Please enter 1 to 5.")
