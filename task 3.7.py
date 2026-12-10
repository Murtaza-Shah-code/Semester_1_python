age=int(input("Tell me your age: "))
student = input("Student (yes/no): ")

is_student = student == "yes"
discount= age<18 or age>65 or is_student

print("student: ",is_student)
print("discount: ",discount)
