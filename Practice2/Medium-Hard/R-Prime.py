num1 = int(input("Enter The Num 1 :"))
num2 = int(input("Enter The Num 2 :"))


j = 2

for i in range(num1 , num2+1):
    is_prime = True

    while j < i:
        if i % j == 0 :
            is_prime = False
            break
        j += 1
    if is_prime:
        print(f"{i} is a Prime Number")       
