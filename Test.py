'''from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

# This will raise an error because Circle doesn't implement all abstract methods
# class Circle(Shape):
#     pass

rect = Rectangle(5, 10)
print(rect.area())        # Output: 50
print(rect.perimeter())   # Output: 30
'''
# class Constructor:
#     def __init__(self,name,age,address):
#         print("Name:",name)
#         print("Age:",age)
#         print("Address:",address)

# obj=Constructor("Yuvaraj","34","Chennai")
    

# x = 5
# print(type(x))

number = 100
number1 =300
print(number+number1)
print(type(number1))