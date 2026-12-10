s = input()      # asdfsdfsdfasdf
part = input()   # sdf

counter = 0
start = 0

while True:
    q = s.find(part, start)
    if q == -1:
        break
    counter += 1
    start = q + 1     # +1 → allows overlaps

print(counter)