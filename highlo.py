import random

def main():

    num = random.randrange(0,100)
    attempts = 0

    while True:
        guess = input("Guess the number, it is between 0 and 100\n")
        try:
            guess = int(guess)
        except ValueError:
            print("Please enter a number\n")
            continue

        if guess < 0 or guess > 100:
            print("Please choose a number between 0 and 100\n")
            continue
        elif guess > num:
            attempts += 1
            print(f"The number is lower! You're at {attempts} tries. \n")
            continue
        elif guess < num:
            attempts += 1
            print(f"The number is higher! You're at {attempts} tries. \n")
            continue
        elif guess == num:
            print(f"You got it! The number was {num}. It took you {attempts} tries!\n")
            break

print("Welcome to high low! The goal is to guess the randomly generated number. It is between 0 and 100. Good luck!")
main()

while True:
    menu = input("Do you want to play again? (Y)es or (N)o?\n")
    menu = menu.lower()
    menu = menu.replace(" ", "")
    if menu == "yes" or menu == "y":
        main()
    elif menu == "no" or menu == "n":
        break
    else:
        print("Please enter a valid repsonse. (Yes or No)\n")
        continue
