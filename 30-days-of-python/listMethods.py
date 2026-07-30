list=[2,2,4,5,6,9,11,11]
#print(list.count(list[0]))
'''count=0
for i in range(len(list)):
    for j in range(len(list)):
       count=list.count(list[i])
        if count >=2:
            list.remove(list[j])
print(list)
'''
unique=[]
for i in list:
    if i not in unique:
        unique.append(i)
print(unique)
