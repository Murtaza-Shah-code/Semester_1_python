a = int(input(":"))
stdt_1 = input(":").split()
stdt_2 = input(":").split()
stdt_3 = input(":").split()
s=[]

if int(stdt_1[1]) >=60:
    s.append(stdt_1[0])
    
if int(stdt_2[1]) >=60:
    s.append(stdt_2[0])

if int(stdt_3[1]) >=60:
    s.append(stdt_3[0])

print(f"Passed: {s}")