#time of the day 6.3

hour =  int(input("What hour it is(24-h): "))

if 22 <= hour <= 23 or 0 <= hour <=5 :
    print(f"{hour} > Night")
elif 6 <=hour <= 11:
    print(f"{hour} > Morning")
elif 12 <= hour <= 17 :
    print(f"{hour} > Afternoon")
elif 18 <= hour <= 21 :
    print(f"{hour} > Eveing")
else: 
    print("Invalid Hour")