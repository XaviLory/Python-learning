import random
print("Welcome to our Guessing Maschine!")

secretnumber = random.randint(1,100)
attemps = 0
guess = int(input("Input your number here sir: "))

while guess != secretnumber and attemps < 10 :
    if guess > secretnumber:
        print("try lower")
    elif guess < secretnumber:
        print("try higher")

    attemps +=1
    print(f"the remaining attemps are {10-attemps}")
    guess = int(input("Input again here: "))

if guess == secretnumber:
    print("Yes you got it!!")
else:
    print(f"You ran out of attemps :<\n the secret number is {secretnumber}")
