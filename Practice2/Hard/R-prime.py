num1 = int(input("Enter The Number  1: "))
num2 = int(input("Enter The Number  2: "))


for num in range(num1 , num2+1):
    i = 2
    is_prime = True

    while i < num :

        if num % i == 0 :
            is_prime = False

        i += 1    

    if is_prime and num > 2:
        print(f"{num} is prime Number")        