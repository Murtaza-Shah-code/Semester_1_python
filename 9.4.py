#9.4
height  = int(input("Height: "))

for i in range(1,height):
    for j in range(i):
        print("*",end=" ")
    print()
for k in range(height, 0, -1):
    for l in range(k):
        print("*",end=" ")
    print()