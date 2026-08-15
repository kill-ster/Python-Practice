exit = True
deposite = 0
checkBal = 0
withDraw = 0

while exit:
    print("Menu : \n 1. Deposite \n 2. WithDraw  \n 3. Check Bakance \n 4. Exit")
    ope = input("Enter The Number : " )

    match ope:

        case '1':
            deposite = int(input("Enter The Deposite Amount : "))
            checkBal = deposite
            print(f"Amount Deposited Succefully : {deposite}")

        case '2':
            withDraw = int(input("Enter The WithDraw Amount "))
            checkBal -= withDraw
            print(f"Amount Deposited Succefully : {withDraw}")
        case '3':
            print(f"Your Total Balance : {checkBal}")
           
        case '4':
            exit = False
            print("You Exit Succefully")