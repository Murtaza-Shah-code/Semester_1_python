#4.5
num = int (input("give me a time in second: "))
years = num//(365*24*3600)
remaining = num%(365*24*3600)
months = remaining//(30*24*3600)
aft_mon = remaining%(30*24*3600)
days = aft_mon//(24*3600)
aft_days = aft_mon%(24*3600)
hours = aft_days//3600
aft_hours = aft_days%3600
min = aft_hours//60
aft_min = aft_hours%60
sec = aft_min

print(f"{years} years {months} months {days} days {hours} hours {min} mins and {sec} seconds")