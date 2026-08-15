startTab = int(input(" Enter The Starting Number : "))
endTab = int(input(" Enter The Ending Number : "))

totalPrime = 0

for i in range(startTab , endTab + 1):
    if i % 2 == 0 :
        print(f"{i} is not a prime number")
    else:
        print(f"{i} is a prime Number")
        totalPrime += 1

print(f"Total Prime Number In range {startTab} to {endTab} is1 {totalPrime}")
