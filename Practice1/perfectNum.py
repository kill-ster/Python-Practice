startTab = int(input(" Enter The Starting Number : "))
endTab = int(input(" Enter The Ending Number : "))


for i in range (startTab , endTab + 1):

    count = 0

    for j in range (1 , i+1):

        if i % j == 0 :
            count += j
       
    if count == i:
        print(f"{i} is a perfect number ")    
    else: 
        print(f"{i} is not perfect /number")    
    
  
          
    