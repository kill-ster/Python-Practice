salary = int(input("Enter Your Salary : "))
creditS = int(input("Enter Your Credit Score : "))
eLoan = int(input("Do Have Any Exsisting Loan :  1.yes 2.no"))
exp = int(input("Do You Have Any Experience : 1.yes 2.no : " ))


if True:
        if salary < 30000 :
                print("Salary Must Be more then 30K")
                
        if creditS < 400 :
                print("Credit Score Must be More Then 400")
                
        if eLoan == 1 :
                print("You Should Not Have Any Loan")
            
        if exp == 2 :
                print("You Should Have Experience To get Loan")
else :
        print("You Are Eligible For The loan")         
