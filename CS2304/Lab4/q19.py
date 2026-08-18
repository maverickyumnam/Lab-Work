nlist = [int(x) for x in input("Enter 6 integers seperated by space: ").split()]
print(type(nlist))
print(f"First element: {nlist[0]}")
print(f"Last element: {nlist[-1]}")
print(f"Reversed: {nlist[::-1]}")
print(f"Alternate elements: {nlist[::2]}")
