num1 = int(input("Enter The Number1 : "))
num2 = int(input("Enter The Number2 : "))

for i in range(num1 , num2+1) :
     for j in range(1 , 11):
          print(f"{i} * {j} = {i*j}")  
           
     print("-"*15) 