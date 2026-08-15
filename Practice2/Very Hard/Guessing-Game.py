num = int(input("Enter The Number Target  " ))
print("\n\n\n\n\n\n\n\n\n\n\n")
attempt =  0

while True:

      guess = int(input("Enter The Number to guess : " ))
      attempt += 1

      if guess == num :
          print(f"Congratulation !! You Guess It In {attempt} Attempt")
          break
      elif guess < num:
           print("Guess Higher")
      else :
           print("Guess Lower")         
            
            