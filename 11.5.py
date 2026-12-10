sen = input("Enter a sentence: ")
words = sen.split()

longest = ""

minus = "-".join(words)


for a in words:
    if len(a) > len(longest):
        longest = a


print(f"Total words: {len(words)} Longest word: {longest} and its length: {len(longest)}")

print(f"Sentence {minus.title()}")





















