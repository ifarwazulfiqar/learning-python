weight=int(input("Enter your weight: "))
chooseType=input("(L)bs or (K)gs: ")
if chooseType=="K" or chooseType=="k":
    weight_in_kg = round(weight * 0.453592)
    print(f'You are {weight_in_kg} kgs.')
elif chooseType=="L" or chooseType=="l":
    weight_in_lb=round(weight/0.453592)
    print(f'You are {weight_in_lb} pounds.')
else:
    print("Invalid Type! Run again and choose the right type.")


