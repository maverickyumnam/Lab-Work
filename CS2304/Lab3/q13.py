num = int(input("Enter a number: "))
sum, count = 0, 0
while num > 0:
    sum += num % 10
    num //= 10
    count += 1
print(f"Sum of digits = {sum}\nNumber of digits = {count}")
