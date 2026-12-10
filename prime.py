a= int(input("give me a whole number(>= 2): "))
found =0
prime = True
d=2

if a ==2:
    found = 0    
else:
    while d<a:
        if a%d==0 :
            found= d
            break
        d+=1

if found==0:
    print(f"{a} is prime ")
else:
    print(f"it is divisible by {found} ")
              

