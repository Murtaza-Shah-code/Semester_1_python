a = float(input("Give me a number: "))
b = float(input("Give me another number: "))
# for a = 3 and b = 5 the first equation will be -32
# for the 2nd equation will be 6.334
first_equation = (a+b)**2/(a-b) 
sec_equation = a+b**2/a-b
print(f"{first_equation:.3f}")
print(f"{sec_equation:.3f}")