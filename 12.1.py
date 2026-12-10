a = [18,22,20,17,25]

sum = 0
count = 0
dig = len(a)

print(f"First: {a[0]} Last: {a[-1]}")

for a in a:
    sum+=a
    count += 1 if a>=20 else 0

print(f"avg : {sum/dig}")

print(f"values above 20: {count}")








      