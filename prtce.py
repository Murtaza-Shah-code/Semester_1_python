a= input().strip()

s = a.split()
clean = []
for w in s:
    clean.append(w.replace("#",""))


result = ("_").join(clean)

print(result)
print(result.find("cat"))
