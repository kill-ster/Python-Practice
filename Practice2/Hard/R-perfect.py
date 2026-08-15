num1 = int(input("Enter The Number  1: "))
num2 = int(input("Enter The Number  2: "))

for num in range(num1 , num2 + 1):
    test = num
    sum = 0
    val = 0
    i = 1


    while i < num :
        if num % i == 0 :
            sum += i

        i += 1
    if sum == test :
        print(f"{sum} is Perfect Number")    
