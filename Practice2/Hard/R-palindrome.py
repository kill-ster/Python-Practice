num1 = int(input("Enter The Number  1: "))
num2 = int(input("Enter The Number  2: "))


for num in range(num1, num2+1):
    test = num
    val = 0
    sum = 0


    while num > 0 :
        val = num % 10

        sum = (sum * 10) + val

        num //= 10

    if sum == test :
        print(f"{test} is a Palindrome")    

