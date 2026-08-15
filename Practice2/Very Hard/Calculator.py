
exit = True

while exit:
    num1 = int(input("Enter The Number 1 : "))
    num2 = int(input("Enter The Number 2 : "))
    opr = input("Enter The Operator / , * , - , + ,  ** , //  : " )

    match opr:

        case '*':
            print(num1*num2)
        case '/':
            print(num1/num2)
        case '-':
            print(num1-num2)
        case '+':
            print(num1+num2)
        case '**':
            print(num1**num2)
        case '//':
            print(num1//num2)

    exit = bool(int(input("Enter '0' to Exit and '1' to Continue   : ")))       