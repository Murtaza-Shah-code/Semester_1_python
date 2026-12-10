import math
bill_amount = float(input("Bill amount: "))
tip_percentage = int(input("Tip percentage: "))
no_people = int(input("Number of people: "))
tip_amount = bill_amount*tip_percentage/100
grand_total = bill_amount + tip_amount
per_person = grand_total/no_people
avg_per_person = math.ceil(per_person)
change = avg_per_person*no_people-grand_total
print(f"=== Spilt the Bill ===")
print(f"Total: {grand_total:.2f}")
print(f"TIP: {tip_amount:.2f}")
print(f"Per people: {avg_per_person:.2f}")
print(f"Change: {change:.2f}")
