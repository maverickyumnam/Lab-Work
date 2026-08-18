nlist = [int(x) for x in input("Enter numbers seperated by space: ").split()]
max_val, min_val, nsum, count = nlist[0], nlist[0], 0, 0
for i in nlist:
    if i > max_val:
        max_val = i
    elif i < min_val:
        min_val = i
    nsum += i
    count += 1
avg = nsum/count
print(f"Maximum: {max_val}\nMinimum: {min_val}\nAverage: {avg}")
