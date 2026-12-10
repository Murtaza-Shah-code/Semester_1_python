a = input()
s = int(input())

q = len(a)
w = q-(2*s)

e = w*"*"
z= a[:s]+e+a[-s::]
print(z)