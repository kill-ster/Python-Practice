num = int(input("Enter Number Of Student : "))
count = 0
sum = 0
highest = 0
lowest = 0
passs = 0
fail = 0


for i in range(1, num+1):

    marks = int(input("Enter The Marks : "))
    count += 1
    sum += marks

    while count == 1:
        highest = marks
        lowest = marks
        break

    if marks > highest:
        highest = marks

    if marks < lowest:
        lowest = marks

    if marks > 33 and marks < 100:
        passs += 1
    elif marks < 33 and marks > 0:
        fail += 1

average = sum / count

print(f"Average Marks : {average}")
print(f"Highest Marks : {highest}")
print(f"Lowest Marks : {lowest}")
print(f"Passing Student : {passs}")
print(f"Failing Student : {fail}")
