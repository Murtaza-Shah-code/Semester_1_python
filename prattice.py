data = {"Mon": {"tea": 2, "juice": 1}, "Tue": {"tea": 1}}
day = data["Mon"]
day["tea"] = day.get("tea", 0) + 3
day["water"] = day.get("water", 0) + 2
data["Tue"]["juice"] = data["Tue"].get("juice", 0) + 4

for label, counts in data.items():
    total = 0
    for qty in counts.values():
        total += qty
    print(label, total)

print(data)