year = int(input("Eneter the Year :"))

if (year % 4 == 0 and year % 100 != 0) and (year % 400 == 0 ) :
    print(f"{year} is Leap Year")
else: 
    print(f"{year} is not leaf Year ")    