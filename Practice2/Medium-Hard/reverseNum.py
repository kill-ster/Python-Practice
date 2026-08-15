num = int(input("Enter The Number : " ))

str = 0
i = 1

while i < num :

    n = num % 10
    str = (str * 10) + n

    num = num // 10

print(f"{str} is Reversed")    


