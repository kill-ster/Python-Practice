name = input("Enter Your Name : ")
math = int(input("Enter Your math Subject Marks : "))
english = int(input("Enter Your english Subject Marks : "))
science = int(input("Enter Your science Subject Marks : "))
sst = int(input("Enter Your sst Subject Marks : "))
hindi = int(input("Enter Your hindi Subject Marks : "))

total = math + english + science + sst + hindi
average = total / 5
percentage = total / 500 * 100

if percentage >= 75 :
    print("Bro You got a 'A' Grade")
    print("Congratulation You Got Destinction")
elif percentage >= 60 :
    print("Bro You got a 'B' Grade")    
elif percentage >= 45 :
    print("Bro You got a 'C' Grade")    
elif percentage >= 33 :
    print("Bro You got a 'D' Grade")    
else :
    print("Bro Sorry ' You got 'F' Grade")    


if math < 33 :
    print(f"You are failed in Math with marks {math}")
if english < 33 :
    print(f"You are failed in english with marks {english}")
if science < 33 :
    print(f"You are failed in science with marks {science}")
if sst < 33 :
    print(f"You are failed in sst with marks {sst}")
if hindi < 33 :
    print(f"You are failed in hindi with marks {hindi}")
    