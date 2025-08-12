import random
def guess(n):
    random_number=random.randint(1,n)
    guess=0
    while (guess!=random_number):
        guess=int(input(f"Enter a number between 1 to {n}:"))
        if(guess<random_number):
            print("Sorry Your guess is low")
        elif(guess>random_number):
            print("Sorry your guess is high")
    print(f"haha,Yes you guessed right! {random_number}")
guess(15)