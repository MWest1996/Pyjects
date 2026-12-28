import random
import time

turn = 1
gamescore = 100
roundscore = 0

while True:
    numofrounds = input("How many rounds would you like to play? (Up to 5)\n")
    try:
        numofrounds = int(numofrounds)
    except ValueError:
        print("Please enter a number")
        continue
    if numofrounds < 1 or numofrounds > 5:
        print("Please choose a number between 1 and 5")
        continue
    else:
        break

while turn <= numofrounds and gamescore > 0:

    # Initialize the deck at the start of the round
    deck = []
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]

    deck = [f"{rank} of {suit}" for suit in suits for rank in ranks]
    random.shuffle(deck)
    
    print(f"Turn {turn} of {numofrounds}\n")

    def dealcard():

        global roundscore
        cardscore = 0
        
        random.shuffle(deck)
        print("Dealing card...\n")
        time.sleep(0.5)
        lastcard = deck.pop()
        if 'King' in lastcard:
            cardscore = 10
        elif 'Queen' in lastcard:
            cardscore = 10
        elif 'Jack' in lastcard:
            cardscore = 10
        elif 'Ace' in lastcard:
            if roundscore > 10:
                cardscore = 1
            else:
                cardscore = 11
        else:
            for x in lastcard.split():
                if x.isdigit():
                    cardscore = int(x)

        roundscore += cardscore
        print(f"Dealt card was {lastcard}, worth {cardscore} points")

    dealcard()
    dealcard()

    while True:
        if roundscore < 21:
            action = input(f"Your current score is {roundscore}. Hit or Stay?\n")
            action = action.lower()
            if action == "hit":
                dealcard()
            elif action == "stay":
                print(f"The score for this hand is {roundscore}.")
                break
            else:
                print("Please choose a valid option")
                continue
        elif roundscore == 21:
            print(f"The score for this hand is {roundscore}.")
            break
        else:
            print(f"Your score is {roundscore}. You bust!")
            break
    if roundscore > 21:
        gamescore -= 21
    else:
        gamescore -= 21 - roundscore

    if turn < numofrounds:
        print(f"Game score is currently {gamescore}, starting next round.")
        roundscore = 0
    else:
        if gamescore < 60:
            print(f"Final score is {gamescore}, rank F. Game over.")
        if gamescore >= 60 and gamescore < 70:
            print(f"Final score is {gamescore}, rank D. Game over.")
        if gamescore >= 70 and gamescore < 80:
            print(f"Final score is {gamescore}, rank C. Game over.")
        if gamescore >= 80 and gamescore < 90:
            print(f"Final score is {gamescore}, rank B. Game over.")
        if gamescore >= 90:
            print(f"Final score is {gamescore}, rank A. Game over.")

    turn += 1


    

