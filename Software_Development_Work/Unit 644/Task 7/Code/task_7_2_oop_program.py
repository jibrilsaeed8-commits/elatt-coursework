"""7.2 Object Oriented Program – Student class with attributes and method."""

class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")

student1 = Student("Sam", "Software Development")
print("--- Student Record ---")
student1.show_info()
