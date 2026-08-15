ang1 = int(input("Eneter angel1 Number :"))
ang2 = int(input("Eneter angel2  Number :"))
ang3 = int(input("Eneter angel3 Number :"))

total = ang1 + ang2 + ang3

if total == 180 :
    if ang1 == 90 or ang2 == 90 or ang3 == 90 :
        print("Its A Right Tringle")
    elif ang1 > 90 or ang2 > 90 or ang3 > 90 :
        print("Its A Accute Tringle")   
    elif ang1 < 90 and ang2 < 90 and ang3 < 90 :
        print("Its A Obtuse Tringle")     
    else:
        print("Its A Invalid Tringle")    