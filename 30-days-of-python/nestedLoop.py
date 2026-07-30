for i in range(0,1):
    for j in range(0,5):
        if j==0 or j==2:
            print("xxxxx")
        else:
            print("xx")
print ("---------------------")
#numbers=[5,2,5,2,2] #F
numbers=[2,2,2,2,5] #L
for number in numbers:
    print("x"*number)
print ("---------------------")
for k in range(0,len(numbers)):
    x=""
    for l in range(0, numbers[k]):
        x+="x"
    #print("x")
    print(x)