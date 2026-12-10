mumber = int(input("number: "))

found = 0

for a in range(1,10):
    for s in range(1,10):
        if a*s== mumber:
            print(f"{a} * {s} ", end=" ")
            found +=1

if found == 0:
    print("no match found")
else :
    print()