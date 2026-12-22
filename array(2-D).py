matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]

print("Element at row 1, column 2:", matrix[1][2])
print("Row-wise traversal:")

for row in matrix:
    print(row)
    total = 0

for i in range(3):
    for j in range(3):
        total += matrix[i][j]
print("Sum of all elements:", total)

rows, cols, base, size = 3, 3, 1000, 4
i, j = 1, 2

address = base + (i * cols + j) * size
print("Address of matrix[1][2]:", address)