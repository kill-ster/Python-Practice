password = input("Enter Your Password : ")

is_upper = False
is_digit = False
is_lower = False
is_special = False

special_char = "@%/%#&"

if len(password) <= 8:
    print("Your password must have 8 character")

for char in password:

    if char >= 'A' and char <= 'Z' :
        is_upper = True
    elif char >= '0' and char <= '9' :
        is_digit = True
    elif char >= 'a' and char <='z' :
        is_lower = True
    elif char in special_char :
        is_special = True
    else :
        print("Invalid Password")


if not is_upper :
    print("Your Password Must Have  atleast 1 Upper case")

if not is_lower :
    print("Your Password Must have atleast 1 lower Number")

if not is_special:
    print("Your Password Must have atleast 1 special")

if not is_digit :
    print("Your Password Must have atleast 1 Number")


if len(password) > 8 and is_upper and is_digit and is_digit and is_lower and is_special :
    print("Your Password Is strong")
else :
    print("Your password is Weak")


