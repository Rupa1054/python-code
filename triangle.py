

# Program to check if three sides form a valid triangle

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

# Triangle condition: sum of any 2 sides must be greater than 3rd side

if (a + b > c) and (a + c > b) and (b + c > a):
    print("The sides form a Valid Triangle")
else:
    print("The sides do NOT form a Valid Triangle")


