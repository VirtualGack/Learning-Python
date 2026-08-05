import random

def get_name():
    name = input("Please enter your name: ")
    while not name: # checks if the name input is empty
        print("Name cannot be empty.") # prints an error message if the name is empty
        name = input("Please enter your name: ")
    return name
def get_played(name):  # later revision to check if name is indexed in scores.txt to determine played status -> will then combine with get_name()
    played = input(f"Hello {name}, have you played this game before? (y/n) ")
    while played.lower() not in ['y', 'n']: # checks if the input is not 'y' or 'n'
        print("Invalid input. Please enter 'y' for yes or 'n' for no.")
        played = input(f"Hello {name}, have you played this game before? (y/n) ")

    if played.lower() == 'n':
        print("No worries! Here's how to play the game:")
        print("1. The computer will randomly select a number between 1 and 100.")
        print("2. You will have a limited number of attempts to guess the number based on the difficulty level you choose.")
        print("3. After each guess, the computer will tell you if your guess is too high, too low, or correct.")
        print("4. If you guess the number within the allowed attempts, you win! Otherwise, you lose.")
        input("press enter to confirm that you have read the instructions and are ready to play.")
    else:
        print("Great! Let's get started.")
    return played
def get_difficulty():
    level = input("Please choose a difficulty level from 1 to 3 (1 being the easiest and 3 being the hardest): ")
    while level not in ['1', '2', '3']:
        print("Invalid input. Please choose a difficulty level from 1 to 3.")
        level = input("Please choose a difficulty level from 1 to 3 (1 being the easiest and 3 being the hardest): ")
    if level == '1':
        choices = 10
        print("You have chosen level 1. You will have 10 attempts to guess the number between 1 and 100.")
    elif level == '2':
        choices = 7
        print("You have chosen level 2. You will have 7 attempts to guess the number between 1 and 100.")
    else:
        choices = 5
        print("You have chosen level 3. You will have 5 attempts to guess the number between 1 and 100.")

    return choices
def get_number():
    number = random.randint(1, 100) # generates a random number between 1 and 100
    return number
def get_guess(choices, number):
    while choices > 0:
        guess = input("Guess a number! ")

        while not str(guess).isdigit() or int(guess) > 100 or int(guess) < 1: # checks if the guess input is a digit and between 1 and 100
            print("Invalid input. Please enter a number between 1 and 100.")
            guess = input("Guess a number! ")
        else:
            guess = int(guess)

        if int(guess) == number:
            print("Congratulations! You guessed the correct number!")
            get_replay()
        elif int(guess) >= number -10 and int(guess) < number:
            print("Your guess is close but low. Try again.")
            choices -= 1
        elif int(guess) < number:
            print("Your guess is too low. Try again.")
            choices -= 1 
        elif int(guess) <= number + 10 and int(guess) > number:
            print("Your guess is close but high. Try again.")
            choices -= 1
        elif int(guess) > number:
            print("Your guess is too high. Try again.")
            choices -= 1
        else:
            print("Sorry, you have no more attempts left. The correct number was", number)
            get_replay()
def get_replay():
    replay = input("Do you want to play again? (y/n) ")
    while replay.lower() not in ['y', 'n']:
        print("Invalid input. Please enter 'y' for yes or 'n' for no.")
        replay = input("Do you want to play again? (y/n) ")
    if replay.lower() == 'y':
        choices = get_difficulty()
        number = get_number()
        print("I have selected a number between 1 and 100.")
        get_guess(choices, number)
    else:
        input("Thank you for playing! Goodbye!")

print("This is a simple number guessing game.")
name = get_name()
get_played(name)
choices = get_difficulty()
number = get_number()
print("I have selected a number between 1 and 100.")
get_guess(choices, number)

