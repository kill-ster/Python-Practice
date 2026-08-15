base = int(input("Enter The Base Value : "))
power = int(input("Enter The Power Value : "))

value = 1

for i in range(power):
    value *= base

print( f"Answer is {value}" )
    