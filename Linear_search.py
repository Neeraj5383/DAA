
numbers = [10, 20, 30, 40, 50]
key = 40

for i, n in enumerate(numbers):
  if n == key:
    print("Element Found ")
    print("Index : ", i)
    break

else:
  print("Element Not Found")
