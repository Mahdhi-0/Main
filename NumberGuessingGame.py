import random

rand = random.randrange(1, 101)
print("-------NUMBER GUESSING GAME--------")
print("GUESS A NUMBER IN BETWEEN 1-100")
while True:
    inp = int(input("ENTER YOUR NUMBER :"))
    if rand < inp:
        print("Too High")
    elif rand > inp:
        print("Too Low")
    elif rand == inp:
        print(f"You find the number.\nThe number was {rand}")
        inp = input("Do you want to play again?\nYES\nNO\n").lower().strip()
        if inp != "yes":
            break
