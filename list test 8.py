k = int(input("the slice: "))
n = int(input("values:"))

a = input().split()


d = k-n

lst = a[d::] + a[:d]
print(lst)
print(a)
