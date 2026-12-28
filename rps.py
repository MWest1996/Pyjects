import random
import time
import sys

# Random is for the random function used by the bot, time is for the delay after move choice, sys is for closing the program if the user enters no, too lazy to properly break it from both loops LOL

def main():

    # Initializes score values
    user_score = 0
    comp_score = 0
    ties = 0

    # This block initializes the user's name
    while True:
        user_name = input("What's your name?\n")
        if type(user_name) != str:
            Print("Enter a valid name")
            continue
        elif len(user_name) > 10:
            Print("Please enter a shorter name. (10 characters or less)")
            continue
        else:
            break

    while True:

        # Verifies user enters a valid response and then starts the game
        user_choice = input("Rock, paper or scissors?\n")
        user_choice = user_choice.lower()
        if user_choice not in ('rock', 'paper', 'scissors'):
            print("Enter a valid option")
            continue
        else:
            comp_choice = random.choice(['rock', 'paper', 'scissors'])
            
            time.sleep(1.0)
            print("Rock...")
            time.sleep(1.0)
            print("Paper...")
            time.sleep(1.0)
            print("Scissors...")
            time.sleep(1.0)
            print("Shoot!")

            print(user_choice.capitalize() + " vs " + comp_choice.capitalize())

            # Checks for a tie, and the possible game states outside of a tie. Then increments the related score variable by 1.
            if comp_choice == user_choice:
                print("It's a tie!")
                ties += 1
            elif user_choice == 'rock':
                if comp_choice == 'scissors':
                    print("You Win!")
                    user_score += 1
                elif comp_choice == 'paper':
                    print("You Lose!")
                    comp_score += 1
            elif user_choice == 'paper':
                if comp_choice == 'rock':
                    print("You Win!")
                    user_score += 1
                elif comp_choice == 'scissors':
                    print("You Lose!")
                    comp_score += 1
            elif user_choice == 'scissors':
                if comp_choice == 'rock':
                    print("You Lose!")
                    comp_score += 1
                elif comp_choice == 'paper':
                    print("You Win!") 
                    user_score += 1

            while True:

                # Provides the score and then asks if the game is to continue.
                repeat = input(f"{user_name} = {user_score}\nCPU = {comp_score}\nTies = {ties}\nPlay again? ")
                repeat = repeat.lower()
                if repeat not in ('yes', 'no'):
                    print("Please enter a valid response (Yes or No)")
                    continue
                elif repeat == "yes":
                    break
                elif repeat == "no":
                    sys.exit(0)


main()
