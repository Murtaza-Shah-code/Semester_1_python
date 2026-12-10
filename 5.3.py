score = int(input("whats your score: "))

if score >=90 and score <=100:
    print("A")
elif score >=75 and score <=89:
    print("B")
elif score >=60 and score <=74:
    print("C")
elif score<60 :
    print("F")
else: 
    print("Invalid Score")