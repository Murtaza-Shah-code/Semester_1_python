val = int(input())
a = input(":").split()
three = input(":").split()

b = a
c = a.copy()
b[int(three[0])] = three[1]
b.append(three[2])

print(a)
print(c)
print(a is b)
