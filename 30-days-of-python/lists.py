names=["Farwa","Arooj","Areej","Khansa","Zainab"]
print(names)
print("-------------")
print(names[0])
print(names[:])
print(names[0:])
print(names[1:4])
print(names[:4])
print(names[:5])
print(names[-3:-1])
print(names[3:])
names[0]="Shehzal"
for name in names:
    print(name)
print("-----------------------------")
nums=[60,69,59,30,88,189,589,545435,868843,5376733,927744]
max=nums[0]
for num in range(len(nums)):
    if nums[num]>max:
        max=nums[num]
print(f"Largest number = {max}")


