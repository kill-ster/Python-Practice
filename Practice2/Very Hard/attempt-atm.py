exit = True
deposite = 0
checkBal = 0
withDraw = 0

userName = "killlster"
password = "kill12345"

attampt = 0

while attampt < 3 :
        user = input("Enter Your UserName :")
        passW = input("Enter Your Password :")
        attampt += 1

            
        if user == userName and passW == password:

            print("Login Succefully")
             
            while exit:
                print("Menu : \n 1. Deposite \n 2. WithDraw  \n 3. Check Bakance \n 4. Exit")
                ope = int(input("Enter The Number : "))
        
                if ope == 1:
                        deposite = int(input("Enter The Deposite Amount : "))
                        checkBal = deposite
                        print(f"Amount Deposited Succefully : {deposite}")
                elif     ope == 3:
                        print(f"Your Total Balance : {checkBal}")
                elif     ope == 4:
                        exit = False     
                elif     ope == 2 :
                        withDraw = int(input("Enter The WithDraw Amount "))
                        if withDraw < checkBal :
                           checkBal -= withDraw
                           print(f"Amount WithDraw Succefully : {withDraw}")
                        else   :
                           print("InSufficient Balance")
                       
                     
                else    :
                        print("Enter Valid Number")

        else:
              print(f"{attampt}st attempt Failed {3-attampt} attempt Have Left")

else:
      print(f"3 Attempt done ' Your Acount Have Been Blocked ")
