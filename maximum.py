numbers = [10, 20, 30, 40, 50]

maximum = numbers[0]

for i in range(1,len(numbers)):
  if numbers[i] > maximum:
    maximum = numbers[i]
    
print("Array Elements : ", numbers)
print("Maximum Element : ", maximum)
