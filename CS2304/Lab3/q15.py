num_sum = 0
for i in range(1,51):
    if i % 2 != 0:
        continue
    num_sum += i
print(f"Sum of even numbers from 1 to 50 = {num_sum}")
