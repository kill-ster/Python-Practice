num = int(input("Enter The Number : " ))

str = 0
i = 1
n = 0

while i < num :


    n = num % 10

    if n > str and str != 0:
        str = str
        
    else:
        str = n    
      

    num = num // 10

print(f"{str} is smallest")