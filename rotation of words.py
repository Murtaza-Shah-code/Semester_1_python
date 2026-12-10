a = input("Enter the first word: ")
b = input("Enter the second word: ")

found = False

if len(a) == len(b):
    for k in range(len(a)):
        rotated = a[k:] + a[:k]

        if rotated == b:
            print("Shift:", k)
            found = True
            break

if not found:
    print("Not a rotation")