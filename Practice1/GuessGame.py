secretNum = 50
attempt = 0

print("Guess Game")

while True:

    guessNum = int(input("Guess The Number : "))
    attempt += 1

    if guessNum < secretNum :
        print("Guess Higher")
    elif guessNum > secretNum :
        print("Guess Lower")
    elif guessNum == secretNum :
        print(f"Congratulation !!! You Guessed it Right : {guessNum}")
        print(f"You Took {attempt} Attempt To Guess")
        break
    else :
        print("Invalid Guess")  

    if attempt == 5:
            print("All 5 Attempt have been Finished")
            break

