num1 = int(input("Eneter First Number :"))
num2 = int(input("Eneter second Number :"))
num3 = int(input("Eneter third Number :"))

if num1 < num2 and num1 < num3 :
    print(f"{num1} is Smallest")
elif num2 < num3 :
    print(f"{num2} is Smallest")   
else: 
    print(f"{num3} is Smallest")  