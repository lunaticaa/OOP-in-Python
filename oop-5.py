# class variables
class person:
    species = "human"
    count_created = 0
    def __init__(self, name, age):
        self.name = name
        self.age = age
        person.count_created += 1

p1 = person("eshak", 34)
p2 = person("madison", 21)
p1.species = "alien"
print(p1.name, p1.age)
print(p2.name, p2.age)

print(person.species)
print(p1.species) #intance attribute
print(p2.species) #human
person.species = "robot"
print(p1.species)
print(p2.species)

print(person.count_created)