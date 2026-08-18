matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]
print(f"Row sums: {[sum(row) for row in matrix]}")
csum = []
for i in range(3):
    lsum = 0
    for j in range(3):
        lsum += matrix[j][i]
    csum.append(lsum)
print(f"Column sums: {csum}")
