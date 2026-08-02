import random

for i in range(5):
    print(random.random())


for i in range(3):
    print(random.randint(1, 9))

names=["Farwa", "Arooj", "Areej", "Khansa", "Zainab"]
print(random.choice(names))

print("--------------------------------")

class Dice:
    def roll(self,a,b):
        print(f"({a},{b})")

a=random.randint(1,9)
b=random.randint(1,9)

dice=Dice ()

dice.roll(a,b)


