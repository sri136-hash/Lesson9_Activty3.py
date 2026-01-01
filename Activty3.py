print("Select your ride\n")
print("1)Bike\n")
print("2)Car\n")

choice=int(input("Enter your choice 1 or 2:\n"))

if choice==1:
    print("What type of bike?\n")
    print("1)Scooty\n")
    print("2)Scooter\n")
    choice1 = int(input("Enter your choice 1 or 2:\n"))
    if choice1==1:
        print("You choose Scooty.\n")
    else:
        print("You choose Scooter.\n")
elif choice==2:
    print("What type of car?")
    print("1)Sedan\n")
    print("2)XUV\n")
    choice2 = int(input("Enter your choice 1 or 2:\n"))
    if choice2==1:
        print("You choose Sedan\n")
    else:
        print("You choose XUV\n")