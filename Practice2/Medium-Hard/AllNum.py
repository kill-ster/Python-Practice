num = int(input("Enter The Number : " ))

str = 0
largest = num%10
smallest = num%10
product = 1
sum = 0
i = 1
n = 0


while i < num :

    n = num % 10

    sum += n
    product *= n

    if n > largest :
        largest = n
    elif  n < smallest:
         smallest = n

    num = num // 10

print(f"{largest} is Largest") 
print(f"{smallest} is Smallest") 
print(f"{sum} is Sum") 
print(f"{product} is Product") 