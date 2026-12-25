class Animal:
    def __init__(self,name, age):
        self.name = name
        self.age = age
    def describe(self):
        print(f"name: {self.name} , age: {self.age}")
    def speak(self):
        print(f"{self.name} makes a sound")

animal1 = Animal("generic animal", 5)
animal1.describe()
animal1.speak()


class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks")
dog1 = Dog("jessy", 6)
dog1.describe()
dog1.speak()

class Cat(Animal):
    def speak(self):
        print(f"{self.name} Meow")

cat1 = Cat("jishy",4)
cat1.describe()
cat1.speak()