userName = "killster"
password = "kill@123"

i = 1 

for i in range(1,4) :
    user = input("Enter Your UserName : ")
    pas = input("Entet Your Password : ")

    if user == userName and pas == password :
        print("Login Succefully")
    else :
        print(f"Try Again , {3-i} Attempt Have Been Left")    
else:
    print("Three Attempt Have Been Finished")
    print("Your Account Have been locked")        