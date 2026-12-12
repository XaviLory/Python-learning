name = input("Input ur name here: ")
password = input("and ur Passwords here: ")
is_blocked = False



if name == "admin" and password == "admin123" and not is_blocked:
    print(f"Welcome {name}")
else:
    print("Invalid credentials")