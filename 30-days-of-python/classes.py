from tkinter.font import names


class Person:
    def __init__(self, name):
        self.name=name


    def talk(self):
        print(f"Hi, I am {self.name}")


person1= Person("Shehzal")
person2=Person("Farwa Zulfiqar")
#print(person1.name)
person1.talk()
person2.talk()
#each object is a different instance of a Person class
