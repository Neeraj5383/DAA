marks = [45, 12, 78, 34, 89]

print("Array:", marks)
print("Index 2 holds:", marks[2])

marks.insert(2, 50)
print("Insert 50 at 2:", marks)

marks.remove(34)
print("Delete 34:", marks)

marks[0] = 99
print("Update index 0:", marks)

for i in range(len(marks)):
    if marks[i] == 78:
        print("78 found at index", i)