#score validity checker
def is_valid_score(score):
    result = True if score >=0 and score <=100 else False
    return result

i = int(input(":"))
print(is_valid_score(i))