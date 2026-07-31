class Mammals:
    def __init__(self, kind):
        self.kind=kind
    def walk(self):
        print(f"{self.kind} is walking.")

class Dog(Mammals):
    def bark(self):
        print(f"{self.kind} is barking.")

class Cat(Mammals):
    def meow(self):
        print(f"{self.kind} is meowing.")

dog1=Dog("Dog")
cat1=Cat("Cat")
dog1.walk()
print("AND")
dog1.bark()
print("---------------------")
cat1.walk()
print("AND")
cat1.meow()

