# 2x + y = 5
# x - y = 1

A = [[2, 1, 5],
     [1, -1, 1]]

factor = A[1][0] / A[0][0]

for j in range(3):
    A[1][j] = A[1][j] - factor * A[0][j]

y = A[1][2] / A[1][1]
x = (A[0][2] - A[0][1] * y) / A[0][0]

print("Row 2:", A[1])
print("y =", y)
print("x =", x)