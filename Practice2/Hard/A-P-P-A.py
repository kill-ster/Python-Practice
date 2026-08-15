num = int(input("Enter The Number : "))

# Keep a backup of the original number for each check
original_num = num

# --- 1. PALINDROME CHECK ---
temp = original_num
reversed_num = 0
while temp > 0:
    digit = temp % 10
    reversed_num = (reversed_num * 10) + digit
    temp = temp // 10

if reversed_num == original_num:
    print(f"{original_num} is a Palindrome Number")


# --- 2. ARMSTRONG CHECK ---
temp = original_num
digit_count = 0
# First, find the total number of digits
while temp > 0:
    digit_count += 1
    temp = temp // 10

temp = original_num
armstrong_sum = 0
# Second, calculate the power sum
while temp > 0:
    digit = temp % 10
    armstrong_sum += digit ** digit_count
    temp = temp // 10

if armstrong_sum == original_num:
    print(f"{original_num} is an Armstrong Number")


# --- 3. PERFECT NUMBER CHECK ---
factors_sum = 0
for i in range(1, original_num):
    if original_num % i == 0:
        factors_sum += i

if factors_sum == original_num and original_num > 0:
    print(f"{original_num} is a Perfect Number")


# --- 4. PRIME NUMBER CHECK ---
is_prime = True
if original_num <= 1:
    is_prime = False
else:
    i = 2
    while i * i <= original_num:
        if original_num % i == 0:
            is_prime = False
            break
        i += 1

if is_prime:
    print(f"{original_num} is a Prime Number") 
    