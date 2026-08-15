num = int(input("Enter The Number : "))

total = 0

for i in range (1 ,num+1) :

    if num % i == 0 :
        total += i
print(f"{total} is sum total divisor of {num}")