jumla = input(":")

jumla = jumla.strip()

jumla = jumla[0].upper()+jumla[1:]


jumla = jumla.__add__(".") if not jumla.endswith(".") else jumla


words = len(jumla.split())

lower = jumla.lower()
vowel = jumla.count("a")
vowel_2 = jumla.count("e")
vowel_3 = jumla.count("i")
vowel_4 = jumla.count("o")
vowel_5 = jumla.count("u")
vowels = vowel+vowel_2+vowel_3+vowel_4+vowel_5

print(f" {jumla} Words: {words} Vowels: {vowels} text at : {jumla.find("text")}")



