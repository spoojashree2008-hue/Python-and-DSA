Numbers = [4, 7, 2, 7, 5]
Largest = max(Numbers)
Numbers = [n for n in Numbers if n != Largest]
Second = max(Numbers)
print("Second largest number:", Second)
