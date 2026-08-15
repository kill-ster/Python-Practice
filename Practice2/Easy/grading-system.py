num = int(input("Enter The Number : " )) 

if num >= 85 and num <= 100:
    print("You Got A Grade")
elif num >=60 and num <85:
    print("You Got B grade")
elif num >= 45  and num < 60:
    print("You Got C Grade")
elif num >= 33 and num < 45 :
    print("You Got D Grade")
elif num < 33  and num >=0:   
    print("you are Failed")
else:
    print("Invalid Value")     