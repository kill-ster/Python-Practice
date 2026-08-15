num = int(input("Enter The Number : "))

i = 2
isPrime = True;
while(i * i <= num):
    if(num % i == 0):
        print("not prime")
        isPrime = False;

    i = i+1

if(isPrime):
    print("prime number")
