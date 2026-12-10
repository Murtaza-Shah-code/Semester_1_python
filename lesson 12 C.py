reading_list = ["Python", "Mathematics", "Physics", "English"]

print("Original list:", reading_list)

old_position = int(input("Enter current position: "))
new_position = int(input("Enter new position: "))

if old_position >= 0 and old_position < len(reading_list):
    if new_position >= 0 and new_position < len(reading_list):

        title = reading_list.pop(old_position)
        reading_list.insert(new_position, title)

        print("Updated list:", reading_list)

    else:
        print("Invalid new position")
else:
    print("Invalid current position")