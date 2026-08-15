num1 = int(input("Enter The Number  1: "))
num2 = int(input("Enter The Number  2: "))


for num in range(num1, num2+1):
    test = num
    str = 0
    mul = 1
    sum = 0

    while num > 0:

       n = num % 10
       str += 1
       num = num // 10

       num = test

       for i in range(1, str+1):
           n = num % 10
           mul = n ** str
           sum += mul
           num = num // 10

    if sum == test:
        print(f"{test} is Armstrong Number")