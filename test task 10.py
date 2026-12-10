text = input("sentence: ").strip()
o_ss = input("old substtring: ")
n_ss = input("new substtring: ")

index = text.find(o_ss)

n_txt = text.replace(o_ss, n_ss)

print(index)

print(n_txt)

