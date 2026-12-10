word = input("Word: ")
f_l = word[0]+word[-1]
w_fl = word[1:-1]
w = len(word)
i = -1

print(w_fl, f_l)

for e in range(w):
    if word[e] == word[i]:
        palindrome = True
    i -= 1

print(f"Palindrome: {palindrome}")
