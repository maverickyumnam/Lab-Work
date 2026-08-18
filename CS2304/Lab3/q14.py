num = int(input("Enter a number: "))
for i in range(1, 11):
    prod = num * i
    if prod > 100:
        print(f"Stopped: next product would exceed 100")
        break
    print(f"{num} x {i} = {prod}")
