age = int(input("Enter age: "))
citi = input("Are you a citizen? (yes/no): ")

if age >= 18 and citi == "yes":
    print("Eligible to vote")
elif age < 18:
    print("Not eligible: must be at least 18 years old")
elif citi == "no":
    print("Not eligible: must be a citizen")
