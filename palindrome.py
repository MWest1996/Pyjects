# Takes a string and checks to see if it's a palindrome 

def main():
    word = input("Enter word to check: \n")

    # Dirty way to sanitize the text, removes spaces and capitalization.
    cleanword = word.replace(" ", "")
    cleanword = cleanword.lower()

    # Passes through the sanitized text into a slice command that steps through the characters backwards and stores them into a new variable
    revword = cleanword[::-1]
    
    def palindrome():
        # Compares the variables
        if cleanword == revword:
            print(f"{word} is a palindrome.")
        else:
            print(f"{word} is not a palindrome.")
    
    # Provides the length of the provided phrase
    def phrasecheck():
        print(f"{word} is {len(cleanword)} characters long without spaces")

    # Creates a loop that runs until a valid response is received. 
    while True:
        action = input("What would you like to do? \n1) Check phrase length\n2) Check palindrome status\n" ))
        try:
            action = int(action)
        except ValueError:
            print("Invalid Response. Please enter 1 or 2")
            continue
        if action > 2 or action < 1:
            print("Invalid Response. Please enter 1 or 2")
            continue
        else:
            break

    # Runs one of the two functions above based on user input
    if action == 1:
        phrasecheck()
    else:
        palindrome()

main()
