class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        return f"{self.name} می‌گوید: هاپ هاپ!"
class Cat(Animal):
    def speak(self):
        return f"{self.name} می‌گوید: میو میو!"
dog = Dog("راکی")
cat = Cat("شیرین")
print(dog.speak())
print(cat.speak())