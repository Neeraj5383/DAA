
#Aim : Search for an Element in a 1-D array using linear search. Explain its time complexity.


numbers = [10, 20, 30, 40, 50]
key = 40

for i, n in enumerate(numbers):
  if n == key:
    print("Element Found ")
    print("Index : ", i)
    break

else:
  print("Element Not Found")


#Conclusion: In the worst case Linear Search may check every element, so it takes O(n) time.
