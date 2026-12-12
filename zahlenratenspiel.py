import random

randoms = random.randint(1, 1000)
attempts = 1

guess = int(input("Put your number here: "))

while guess != randoms and attempts < 10:
    if guess > randoms:
        print("Try lower")
    else:
        print("Try higher")

    attempts += 1
    print(f"Remaining attempts: {10 - attempts}")

    guess = int(input("Try again here: "))

if guess == randoms:
    print("Yeah, you got it!")
else:
    print(f"Game over! The number was {randoms}.")