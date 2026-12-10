#triangle task 6.4

a = float(input("Enter first Side: "))
b = float(input("Enter second Side: "))
c = float(input("Enter third Side: "))

sides = sorted([a,b,c])
a = sides[0]
b = sides[1]
c = sides[2]

if a<=0 or a+b <= c:
    print("Invalid triangle")
else: 
    if a == b == c:
        print("Equilateral Triangle")
    elif a == b or a == c or b == c:
        print("Isoceles")
    else:
        print("Scalene")
    
    if  abs(a*a + b*b -c*c) <0.001:
        print("Right Angled")
    elif (a*a + b*b > c*c):
        print("Acute")
    else: 
        print("obtuse")