#constructor
import re

class Test():
    def__init__(self,a,b,c):
        print(a,b,c)
        print("this is init")

obj=Test(1,2,3)       


class Test():

    def __init__(self,a,b,c):
        print(a,b,c)
        self.x = a
        self.y = b
        self.z = c
        print("this is init")

    def display(self):
        return self.x, self.y, self.z


obj = Test(1,2,3)
print(obj.display())




class Test2():
    a = 10
    b = 11

    def __str__(self):
        return f"value of a is {self.a} and value of b is {self.b}"

obj = Test2()
print(obj)