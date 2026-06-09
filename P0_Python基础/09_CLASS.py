# class Car:
#     pass
#
# c1 = Car()
# c1.color = "red"
# c1.name = "CAR"
# c1.price = 200000
# print(c1.__dict__)

class Car:
    version = "1.0"  # 类属性

    def __init__(self, color, name, price):
        self.color = color
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.color} {self.name} {self.price}"

    def __eq__(self, other):  # __lt__, __le__, __gt__, __ge__
        return self.color == other.color and self.name == other.name

    def act(self, state: str = "default"):
        print(f"{self.name} - {state}")
        return "done"

c1 = Car("red", "CAR", 200000)
c2 = Car("red", "CAR", 100000)
print(c1, c1.version, Car.version)
print(c1.__dict__)
print(c1.act("running"))
print(c1.act())
print(c1 == c2)
