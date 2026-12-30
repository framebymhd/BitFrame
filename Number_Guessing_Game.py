
import random

while True:
    # Generate a random number
    number_com = random.randint(1, 100)
    # print(number) #testing
    temp = 0

    print("\nWelcome to Number Guessing Game!")
    print("I have chosen a number between 1 and 100.")

    while True:
        guess = int(input("Enter your guess: "))
        temp += 1

        if guess > number_com:
            print("My number is smaller!")

        elif guess < number_com:
            print("My number is bigger!")

        else:
            print("Greattt!")
            print("Number of attempts:", temp)
            break

    # Ask to play again
    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again not in ["yes", "y"]:
        print("Thanks for playing!\nGoodbye!")
        break
