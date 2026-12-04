from random import randint
Answer = randint(1,100)
Guessed = False
counter = 0#Keeps track of guesses
while Guessed == False:
    user_guess = int(input("Enter your guess of the number from 1-100: "))
    counter += 1
    if user_guess == Answer:
        print(f"You guessed the number correctly in {counter} tries!")#Win
        break
        Guessed = True
    elif user_guess > Answer:
        print("Your guess was too high")
    elif user_guess < Answer:
        print("Your guess was too low")
    print(f"You have currently tried {counter}/5 guesses\n")

    if counter == 5 and Guessed == False:
        print(f"You have Lost. The number was {Answer}.")#Lose
        break
