#ext calculator

a = int(input("give me a number: ")) #first number
b = int(input("give me another number: ")) #second number

print(f"Sum: {a+b:12,.2f}")
print(f"Difference: {a-b:12,.2f}")
print(f"product: {a*b:12,.2f}")
print(f"quotient: {a/b:12,.2f}")
print(f"floor division: {a//b:12,.2f}")
print(f"remainder: {a%b:12,.2f}")
print(f"def multiplication: {a**b:12,.2f}")
print(f"average: {(a+b)/2:12,.2f}")
print(f"a is {a/b:.1%}% of b")