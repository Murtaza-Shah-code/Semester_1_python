#lettter report
sen = input("write a sentence: ")

vowels = 0
cons = 0
digit = 0
spaces = 0
for ch in sen:
    if ch.isalpha():
        if ch.lower() in "a,e,i,o,u":
            vowels+=1
        else:
            cons+=1
    if ch.isdigit():
        digit +=1
    if ch in " ":
        spaces +=1
print(f"Vowels: {vowels}")
print(f"Consonants: {cons}")
print(f"digit: {digit}")
print(f"Spaces: {spaces}")