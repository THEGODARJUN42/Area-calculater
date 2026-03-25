from abc import ABC,abstractmethod
class Polygon(ABC):
    @abstractmethod
    def area(s): pass
class Square(Polygon):
    def __init__(s,x): s.x=x
    def area(s): return s.x*s.x
class Rectangle(Polygon):
    def __init__(s,a,b): s.a=a; s.b=b
    def area(s): return s.a*s.b
class Triangle(Polygon):
    def __init__(s,a,b,c): s.a=a; s.b=b; s.c=c
    def area(s):
        p=(s.a+s.b+s.c)/2
        return (p*(p-s.a)*(p-s.b)*(p-s.c))**0.5
t=input("what shape do u want? ")
if t=="square": shape=Square(float(input("side pls: ")))
elif t=="rectangle": shape=Rectangle(float(input("side1: ")),float(input("side2: ")))
else: shape=Triangle(float(input("side1: ")),float(input("side2: ")),float(input("side3: ")))
print("area is",shape.area())