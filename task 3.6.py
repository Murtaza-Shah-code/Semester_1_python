year = int(input("giveme a yyear: "))
leap = (year % 4 == 0 and year % 100 != 0) or year % 400 ==0

print(f"It is a leap year: {leap}")