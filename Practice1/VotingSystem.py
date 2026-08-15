age = int(input("Enter Your Age : "))
nation = input("Enter Your Nationality : ")
record =  int(input("Have Any Criminal Record : 1. 'yes' or 2.'no' "))

if age >= 18 and nation == 'india' and record == 2 :
   print("You Are Elagibale To vote ") 
else :
   print("You are Not Elagible")
