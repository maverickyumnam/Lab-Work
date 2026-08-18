marks = int(input("Enter marks: "))

if marks <= 100 and marks >= 0:
    if marks >= 90:
        print("Grade: A")
    elif marks >= 75 and marks <= 89:
        print("Grade: B")
    elif marks >= 60 and marks <= 74:
        print("Grade: C")
    elif marks >= 40 and marks <= 59:
        print("Grade: D")
    elif marks < 40:
        print("Grade: F")
else:
    print("Invalid marks!")
