emp_name = input("Enter Your name : ")
salary = int(input("Enter Your Salary : "))
yearOfExp = int(input("Enter Years Of Experience : "))

HRA = (salary*20)/100
DA =  (salary*15)/100
PF = (salary*12)/100

totalAlc = HRA + DA + PF

if yearOfExp >= 10 :
    salaryF = salary + (salary*20)/100
elif  5 >= yearOfExp <= 10 :
    salaryF = salary + (salary*10)/100
else :
    salaryF = salary + (salary*5)/100

totalSal = salaryF + totalAlc

print(totalSal)
