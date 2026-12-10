import random
a = random.randint(1,10)
b = random.randint(1,10)

while a==b:
    b = random.randint(1,10)

c = random.randint(1,10)

while c==a or c==b:
    c = random.randint(1,10)

x = int(input("give me 3 numbers:"))
y = int(input("give me 3 numbers:"))
z = int(input("give me 3 numbers:"))



