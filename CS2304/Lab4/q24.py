olist = [int(x) for x in input("Enter numbers seperated by space: ").split()]
print(f"Original list: {olist}")
nlist = []
for i in olist:
    if i not in nlist:
        nlist.append(i)
print(f"List without duplicates: {nlist}")
