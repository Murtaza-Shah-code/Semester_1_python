#age checker

count = 0



while count < 3:
    
    age = int(input("Age: "))
    
    if 0 > age or age > 120 and count != 3:
        print("Try again")
        count += 1
        continue
    elif 0 < age < 120:
        print(age)
        break
    else:
        break
        


