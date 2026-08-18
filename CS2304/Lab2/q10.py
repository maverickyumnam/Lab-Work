num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if num1 >= num2:
    if num1 > num3:
        larg = num1
    else:
        larg = num3
elif num2 >= num1:
    if num2 > num3:
        larg = num2
    else:
        larg = num3

print(f"The largest number is {larg}")
