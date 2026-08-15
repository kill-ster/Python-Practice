num = int(input(" Enter The Number  to get armstrong Number: "))


orginal = num
digits = 0
temp = num

while temp > 0 :
    temp = temp // 10
    digits += 1

temp = num
sum = 0
digit = 0

while temp > 0 :
    digit = temp % 10
    sum = sum + digit ** digits
    temp = temp // 10

if sum == orginal:
    print(f"{num} is a armstrong number")
else:
    print(f"{num} is not a armStrong Number")        