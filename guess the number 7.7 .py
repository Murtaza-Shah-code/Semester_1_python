
import random
sec = random.randint(1,100)

counter = 0
guess = int(input("guess a num(1-100): "))

    
if 0 > guess or guess > 100 :
    guess= int(input("invalid number. try again: "))
else:
    while counter<100:
        counter += 1
        if guess == sec :
            print("correct")
            break
        elif guess>sec:
            guess = int(input("Lower: "))
        elif guess<sec:
            guess = int(input("Higher: "))
        else:
            break

