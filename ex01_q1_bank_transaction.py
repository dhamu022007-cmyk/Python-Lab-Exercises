# 1. A bank customer has an account with some initial balance.
# The customer can perform one transaction: deposit or withdraw money. Your task is
# to write a Python program that Reads the initial account balance. Reads the type of
# transaction, Reads the transaction amount, Updates the balance based on the
# transaction. Print the updated balance.

B=float(input("Enter your initial balance: "))
print("Enter your choice:")
choice=int(input("Press 1 for Deposit \n Press 2 for Withdrawl\n "))
if choice==1:
   D=float(input("Enter the Amount to be Deposited:"))
   if D < 1000:
      print("\nThe basic amount to be deposited should be Greater than 1000")
   else:
      print("\nDEPOSITED SUCCESSFULLY")
      print("_______________________")
      print("Current balance: ",B+D)
      print("_______________________")
elif choice==2:
   W=float(input("Enter the amount to be Withdraw: "))
   if B-W<1000:
      print("\nYou can Only Withdraw upto Rs. ",B-1000)
   else:
      print("\nWITHDRAWN SUCCESSFULLY")
      print("_______________________")
      print("Current balance: ",B-W)
      print("_______________________")
else:
   print("\nInvalid Choice")
