numbers = [5, -3, 8, -10, 2, -4]

for i in range(len(numbers)):
    if numbers[i] < 0:
        numbers[i] = 0

print(numbers)
