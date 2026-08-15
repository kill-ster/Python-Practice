num = int(input("Enter The Number : " ))

str = 1
i = 1

while i < num :

    n = num % 10
    str *= n

    num = num // 10

print(f"{str} is Reversed")    
