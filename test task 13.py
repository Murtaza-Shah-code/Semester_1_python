mail = input("Email: ").strip()
user = mail.split("@")

print(f"username: {user[0]}")
print(f"domain: {user[1]}")

