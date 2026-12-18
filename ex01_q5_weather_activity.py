# 5. Write a Python program to print the appropriate message depending on the value of
# the variables temperature and humidity as given as below. Assume that the
# temperature can only be warm and cold and the humidity can only be dry and
# humid.
#
# Temperature Humidity Activity
# Warm Dry Play Basketball
# Warm Humid Play Tennis
# Cold Dry Play Cricket
# Cold Humid Swim

print("Enter the type of temperature\n 1.WARM\n 2.COLD")
choice1=int(input("Enter your choice:"))
if(choice1==1):
    print("Enter the type of humidity\n 1.Dry\n 2.Humid")
    choice2=int(input("Enter your choice:"))
    if(choice2==1):
        print("PLAY BASKETBALL")
    elif(choice2==2):
        print("PLAY TENNIS")
    else:
        print("INVALID CHOICE")
elif(choice1==2):
    print("Enter the type of humidity\n 1.Dry\n 2.Humid")
    choice3=int(input("Enter your choice:"))
    if(choice3==1):
        print("PLAY CRICKET")
    elif(choice3==2):
        print("SWIM")
    else:
        print("INVALID CHOICE")
else:
    print("INVALID CHOICE")
