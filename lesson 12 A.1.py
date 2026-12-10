numbers = []

for i in range(5):
    n = int(input("Enter a number: "))
    numbers.append(n)

print("Smallest:", min(numbers))
print("Largest:", max(numbers))
print("Sum:", sum(numbers))
