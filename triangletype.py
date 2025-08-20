
# Program to check triangle validity and type

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

# Step 1: Check validity
if (a + b > c) and (a + c > b) and (b + c > a):
    print("The sides form a Valid Triangle")

# Step 2: Identify Type
    if a == b == c:
        print("Type: Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Type: Isosceles Triangle")
    else:
        print("Type: Scalene Triangle")
else:
    print("The sides do NOT form a Valid Triangle")



 # Program to check if sides form a valid triangle and right-angled triangle

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

# Step 1: Check triangle validity
if (a + b > c) and (a + c > b) and (b + c > a):
    print("The sides form a Valid Triangle")

    # Step 2: Find the largest side (hypotenuse candidate)
    largest = max(a, b, c)

    # Step 3: Check Pythagoras theorem
    if largest == a and a*a == b*b + c*c:
        print("Type: Right-Angled Triangle")
    elif largest == b and b*b == a*a + c*c:
        print("Type: Right-Angled Triangle")
    elif largest == c and c*c == a*a + b*b:
        print("Type: Right-Angled Triangle")
    else:
        print("It is NOT a Right-Angled Triangle")
else:
    print("The sides do NOT form a Valid Triangle")