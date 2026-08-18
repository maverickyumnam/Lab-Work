num = int(input("Enter an integer: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")

if num != 0:
    if num % 2 == 0:
        print("Even")
    elif num % 2 != 0:
        print("Odd")
else:
    print("Zero")
