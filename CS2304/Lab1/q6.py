time = int(input("Enter time in seconds: "))

temp = time

hours = temp // 3600
temp %= 3600

minutes = temp // 60
temp %= 60

seconds = temp

print(f"{hours} Hours, {minutes} Minutes, {seconds} Seconds")
