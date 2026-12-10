word_first = input("give me a word: ")
sec_word = input("give me the second word: ")
print(f"Identical: {word_first==sec_word}")
print(f"first comes earlier alphabetically: {word_first<sec_word}")
print(f"First word is longer: {len(word_first)>len(sec_word)}")
 