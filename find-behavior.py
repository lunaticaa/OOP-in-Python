class Person:
    def __init__(self, name, age):
        print("Creating a person object")
        self.name = name
        self.age = age
    def introduce(self):
        print("Hi, my name is", self.name, "and i am", self.age, "years old")
    def birthday(self):
        self.age = self.age + 1

P1 = Person("Kevin", 30)
P1.introduce()

P1.birthday()
P1.introduce()