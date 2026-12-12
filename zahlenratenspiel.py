import random 

randoms = random.randint(1,1000)
attemps = 1

urgues = int(input("put ur number here:"))
while urgues != randoms and attemps < 2:
    attemps += 1
    if urgues > randoms:
        print("try lower")
    elif urgues < randoms:
        print("try higher")
    print(f"remaining attemps:{attemps}")
    urgues = int(input("try again here:"))

print("Yeah you got it!")