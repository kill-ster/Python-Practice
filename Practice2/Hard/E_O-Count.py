num1 = int(input("Enter The Number  1: "))
num2 = int(input("Enter The Number  2: "))

even = 0
odd = 0

for num in range(num1 , num2+1) :


        if num % 2 == 0 :
              print(f"{num} is Even Number")
              even += 1
        else :
              print(f"{num} is Odd")  
              odd += 1    

print(f"{even} even are There")
print(f"{odd} odd are there")   