list = [2,6,8,5,0,7,9,6,7]

new_list = []

for i in list:

    if i not in new_list:
        new_list.append(i)

print(new_list)