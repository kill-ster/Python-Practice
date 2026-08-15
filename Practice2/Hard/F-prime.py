num1 = int(input("Enter The Number  1: "))
num2 = int(input("Enter The Number  2: "))

for num in range(num1 , num2):
    is_prime = True
    count = 0
    i = 2

    if num < 3 :
        continue

    while i < num :

        if num % i ==  0:
            is_prime = False
        i += 1


    if is_prime:
        print(f"{num} is prime")
        count += 1
