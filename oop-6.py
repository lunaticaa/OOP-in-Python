class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age})"

    def __repr__(self):
        return f"person(name= {self.name!r}, age={self.age})"
p1 = person("eshak", 34)
p2 = person("madison", 21)

print(p1)
print(p2)

People = [p1, p2]
print(People)

s = "Kevin\nin"
print(s)
print(repr(s))