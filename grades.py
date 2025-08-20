
# Program to calculate grade based on marks

marks = int(input("Enter marks (0-100): "))

if 90 <= marks <= 100:
    print("Grade: A")
elif 80 <= marks <= 89:
    print("Grade: B")
elif 70 <= marks <= 79:
    print("Grade: C")
elif 0 <= marks < 70:
    print("Grade: Fail")
else:
    print("Invalid marks entered!")