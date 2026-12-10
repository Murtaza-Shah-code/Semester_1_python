line = input("Enter comma-separated values: ")


words = [w.strip() for w in line.split(",") if w.strip()]


count = len(words)


result = "|".join(words)

print("Words:", words)
print("Count:", count)
print("Joined:", result)