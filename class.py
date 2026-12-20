class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

P1 = Person("Kavin", 30)
P2 = Person()

print(P1)
print(P2)
print(type(P1))

P1.name = "Kevin"
P1.age = 30

P2.name = "june"
P2.age = 50

print(P1.name, P1.age)
print(P2.name, P2.age)