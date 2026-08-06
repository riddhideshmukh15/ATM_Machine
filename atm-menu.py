balance=1000
while True: 
 print("welcome to the atm menu")
 print("1:check money")
 print("2:deposit money")
 print("3:withdraw money")
 print("4:exit")
 choice=input("Enter your choice(1-4):")
 if choice=="1":
  print(f"Your current balance is rupees {balance}")
 elif choice=="2":
  amount=float(input("Enter amount to deposite:rupees"))
  if amount>0:
          balance+=amount
          print(f"new balance: rupees {balance}")
  else:
       print("please enter valid amount")
 elif choice=="3":
    amount=float(input("enter the amount to withdraw:"))
    if amount<=0:
      print("enter valid number")
    elif amount>balance:
      print("insufficient balance")
    else:
      balance-=amount
      print(f"remaining balance:rupees{balance}")
 elif choice=="4":
   print("thank you for using our atm!")
   break
 else:
    print("invalid choice! please enter 1 to 4")
