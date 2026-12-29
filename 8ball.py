import random
import time

def main():

    answers = [
                "It is certain",
                "It is decidedly so",
                "Without a doubt",
                "Yes, definitely",
                "You may rely on it",
                "As I see it, yes",
                "Most likely",
                "Outlook good",
                "Yes",
                "Signs point to yes",
                "Reply hazy, try again",
                "Ask again later",
                "Better not tell you now",
                "Cannot predict now",
                "COncentrate and ask again",
                "Don't count on it",
                "My reply is no",
                "My sources say no",
                "Outlook not so good",
                "Very doubtful",
            ]
    random.shuffle(answers)
    random.shuffle(answers)
    random.shuffle(answers)
    
    question = input("What is your question for the magic 8 ball?\n")

    print("Thinking...")
    time.sleep(1.0)

    print(f"The magic 8 ball says '{answers[0]}'.")

main()
while True:
    menu = input("Would you like to ask another question? (Y)es or (N)o\n")
    menu = menu.lower()
    menu = menu.replace(" ", "")
    if menu not in ("no", "yes", "y", "n"):
        input("Please enter a valid response. (Y)es or (N)o\n)")
        continue
    elif menu == "yes" or menu == "y":
        main()
    elif menu == "no" or menu == "n":
        break
