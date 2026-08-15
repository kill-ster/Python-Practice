num = int(input("Enter The Number : " ))

test = num
str = 0

for i in range(1 ,num):

    if num % i == 0 :
       str += i      




if str == test:
    print(f"{num} is Perfect Number") 
else:
    print(f"{num} is Not Perfect Number")  