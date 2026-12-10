print("Welcome to our Data Analysator")
name = (input("What's ur name? "))
age = int(input("How old are you? "))
height = float(input("How tall are you? "))
student = input("Are you a student?(True/False) ")


print(type(name))
print(type(age))
print(type(height))
print(type(student))

print(f"Hallo {name}")
print(f"You are {age} years old.")
print(f"Your height ist {height}")
if student == "True":
    print("You're a student")
else:
    print("Oh so you're not a student")

