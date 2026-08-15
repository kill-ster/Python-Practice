num = int(input("Enter The Number : " ))
test = num
str = 0

while num > 0:

    n = num % 10
    str = (str * 10) + n

    num = num // 10


if str == test:
    print(f"{str} is Palindrome Number") 
else:
    print(f"{str} is Not Polindrome Number")    
