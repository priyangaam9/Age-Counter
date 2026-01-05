
age = int(input("Enter your age: "))
if age <= 0:
    print("Error: Age can't be less than or equal to 0.")
elif age > 120:
    print("Error: Age is not realisitc.")
else:
    print("Age entered is valid.")
    if age % 2 == 0:
        print("The age is even.")
    else:
        print("The age is odd.")
