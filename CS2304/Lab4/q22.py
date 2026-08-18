nlist = [int(x) for x in input("Enter numbers seperated by space: ").split()]
key = int(input("Enter number to search: "))
count = 0
for i in range(len(nlist)-1):
    count += 1
    if nlist[i] == key:
        print(f"{key} found at index {i} (after {count} comparisons)")
        break
