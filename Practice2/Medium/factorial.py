num = int(input("Enter The Number : "))
mul = 1

for i in range(1 , num+1) :
    mul *= i

print(f"factorial of {num} is {mul}")