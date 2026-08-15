deposit = 0
withDraw = 0
checkBal = 0

while  True:
    print("Enter The Option choosing Any Number : ")
    print("1. Deposit")     
    print("2. Withdraw")     
    print("3. Check Balance")     
    print("4. Exit")

    i = int(input("Enter The Number : "))

    if i == 1 :
        deposit = int(input("Enter Your Deposit Amount : "))

        if deposit > 0 :
            print(f"RS {deposit} has been Desposited Sucessfully")
            checkBal = deposit
        else :
            print("Invalid Amount")    
    elif i == 2 :
        withDraw = int(input("Enter The Withdraw Amount : "))

        if withDraw <= deposit :
            print(f"RS {withDraw} have been Withdraw Sucessfully")
            checkBal = checkBal-withDraw
        else:
            print("Insufficient Fund")
    elif i == 3 :
        print(f"Rs {checkBal} is your Total Balance")

    elif i == 4 :
        print("Your Have Been Exit ' Thank You !")
        break

    else :
        print("Choose The options Given Only")



   

    


