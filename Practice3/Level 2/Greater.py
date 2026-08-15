list = [50, 65, 80, 20, 10, 35, 45, 10]


for i in list[:]:
    if i < 50:
        list.remove(i)

print(list)
