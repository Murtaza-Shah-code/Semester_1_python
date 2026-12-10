a_1 = input(":").split()
a_2 = input(":").split()
s = set()
common = sorted(a_1 or a_2)
even = {x for x in common if int(x) % 2 == 0 }

alll = a_1 and a_2
alll.sort(reverse=True)
print(common)
print(even)

print(alll)