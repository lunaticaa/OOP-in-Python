class Person:
    def __init__(self, name, age):
        print("Creating a person object")
        self.name = name
        self.age = age
    def introduce(self):
        print("Hi, my name is", self.name, "and i am", self.age, "years old")
    def birthday(self):
        self.age = self.age + 1

people = [
    Person("Kevin", 33),
    Person("olagh", 13),
    Person("mamad", 45)
]

for person in people:
    person.introduce()
    
for person in people:
    person.birthday()
for person in people:
    person.introduce()