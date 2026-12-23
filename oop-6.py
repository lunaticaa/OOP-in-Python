class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age})"
p1 = person("eshak", 34)
p2 = person("madison", 21)

print(p1)