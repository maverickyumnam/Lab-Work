num1 = int(input("Enter first number: "))
oper = input("Enter operator (+, -, *, /): ")
num2 = int(input("Enter second number: "))

if oper == "+":
    print(f"{num1} + {num2} = {num1 + num2}")
elif oper == "-":
    print(f"{num1} - {num2} = {num1 - num2}")
elif oper == "*":
    print(f"{num1} * {num2} = {num1 * num2}")
elif oper == "/":
    if not num2 == 0:
        print(f"{num1} / {num2} = {num1 / num2}")
    else:
        print("Error: Division by zero is not allowed")
else:
    print("Invalid operator")
