class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print(f"نام: {self.name}، سن: {self.age}")
s1 = Student("مریم", 20)
s1.display()