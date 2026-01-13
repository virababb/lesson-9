medical = input("Do you have a medical course? (Y/N)")
attendance = int(input("What is your attendance?"))

if medical == ("Y"):
    print("Allowed")
else:
    if attendance > 75:
        print("Allowed")
    else:
        print("Not allowed")