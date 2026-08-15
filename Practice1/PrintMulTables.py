startTab = int(input(" Enter The Starting Table Number : "))
endTab = int(input(" Enter The Ending Table Number : "))


for i in range(startTab , endTab + 1) :
    for j in range (1, 11):
        print(f"{i} * {j} = {i*j}")
    print('-' * 10)


print("All The Tables have been printed")