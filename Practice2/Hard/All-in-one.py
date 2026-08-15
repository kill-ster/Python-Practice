# Fix: Added quotes inside the input function
num = int(input("Enter The Number: ")) 
original_num = num 

# Handle the edge case of 0 immediately
if num == 0:
    print("Total digits: 1\nReversed number: 0\nProduct of digits: 0\nSum of digits: 0\nLargest digit: 0\nSmallest digit: 0\n0 is a Palindrome Number\n0 is a Composite Number")
else:
    # Initialize tracking variables using the last digit
    large = num % 10
    small = num % 10
    reversed_num = 0
    sum_digits = 0
    pro = 1
    digit_c = 0

    # Single pass loop to gather all basic digit metrics
    while num > 0:
        temp = num % 10 
        reversed_num = (reversed_num * 10) + temp  # Also serves as the reversed number
        sum_digits += temp
        pro *= temp
        digit_c += 1
        
        if temp > large:
            large = temp
        if temp < small:
            small = temp
            
        num //= 10 

    # Print Collected Metrics
    print(f"Total digits: {digit_c}")
    print(f"Reversed number: {reversed_num}")
    print(f"Product of digits: {pro}")
    print(f"Sum of digits: {sum_digits}")
    print(f"Largest digit: {large}")
    print(f"Smallest digit: {small}")

    print("\n--- PROPERTIES SYSTEM ---")

    # 1. PALINDROME CHECK (Reused reversed_num from above)
    if reversed_num == original_num:
        print(f"{original_num} is a Palindrome Number")

    # 2. ARMSTRONG CHECK (Reused digit_c and original_num data)
    temp = original_num
    armstrong_sum = 0 
    while temp > 0:
        digit = temp % 10
        armstrong_sum += digit ** digit_c  # Uses the digit count found in loop 1
        temp //= 10
    if armstrong_sum == original_num:
        print(f"{original_num} is an Armstrong Number")

    # 3. PERFECT NUMBER CHECK (Optimized loop to check up to num // 2)
    factors_sum = 0
    for i in range(1, (original_num // 2) + 1):
        if original_num % i == 0:
            factors_sum += i
    if factors_sum == original_num and original_num > 1:
        print(f"{original_num} is a Perfect Number")

    # 4. PRIME NUMBER CHECK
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
    else:
        print(f"{original_num} is a Composite Number")
