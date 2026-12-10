alphabet = "abcdefghijklmnopqrstuvwxyz"
word = "a b"
k = 1
result = ""

for ch in word:
    i = alphabet.find(ch)
    if i == -1:
        result += ch
    else:
        result += alphabet[(i + k) % 26]

print(result)