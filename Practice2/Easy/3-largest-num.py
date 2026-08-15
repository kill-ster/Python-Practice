num1 = int(input("Eneter First Number :"))
num2 = int(input("Eneter second Number :"))
num3 = int(input("Eneter third Number :"))

if num1 < num2 and num3 < num2 :
    print(f"{num2} is Larger")
elif num2 < num1 and num3 < num1 :
    print(f"{num1} is Larger")   
else: 
    print(f"{num3} is largest")     