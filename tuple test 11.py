reg_names = input().split()
m = int(input())
p = set()
data = set()
both = []
none = []
unexp = []
uniq = set()

for r in range(m):
    s = input().split()
    if "python" in s or "Python" in s:
        p.add(s[1])
    elif "data" in s or "Data" in s:
        data.add(i)


    if s[1] in p and data:
        both.append(r)
    elif s[1] not in p and data:
        none.append(r)

    if s[1] not in reg_names:
        unexp.append(s[1])

    uniq.add(s[1])


for i in reg_names:
    if i in p and i in data:
        both.append(i)
    elif i not in p and i not in data:
        none.append(i)

print("Attended: ", reg_names)
print(f"unique : {uniq}")
print(f"unexpected: {unexp}")
print(f"both: {both}")
print(f"absent: {none}")