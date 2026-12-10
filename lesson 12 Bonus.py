reading_list = ["Python", "Mathematics", "Physics"]

new_title = input("Enter a title: ")

exists = False

for title in reading_list:
    if title.lower() == new_title.lower():
        exists = True

if exists:
    print("This title already exists")
else:
    reading_list.append(new_title)
    print(reading_list)