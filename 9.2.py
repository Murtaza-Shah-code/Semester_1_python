
size = int(input("size (2-9): "))

for i in range(1,size+1):
    print(i, end =" ")
    for j in range(1,size+1):
        print(f"{i*j:3}", end=" ")
    print()