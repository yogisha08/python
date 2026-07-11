#multiple inheritance
class Parent1():

    def __init__(self):
        print("from parent 1")
    a=10

class Parent2():
    def __init__(self):
        print("from parent 2") 
    b=11

class Child(Parent1, Parent2):
    def __init__(self):
        super().__init__()
        Parent2__init__(self)

    d=100

print("mro for child class",Child.__mro__)


#encapsulation (data access modifier)

class Parent():
    data="Broadway"
    __college="KMC"

    def display(self):
        return f'college name is {self.__college}'

    def __details(self):
        return{
            "data":self.data,
            "college":self.__college
        }  

    def detail2(self):
        return self.__details()     

class Child(Parent):

    def display_detail(self):
        self__college="Trinity"#doesnot update parent class attrs but create class attrs in child
        return self.detail2()         

#obj=Parent()
#print(obj.data)
##print(obj.__college)
#print(obj.display())
##print(obj.__detail) error aaucha print garda
#print(obj.detail2())


obj=Child()
print(obj.display_detail())


class Product():
    product_id:577
    product_name:"s20"
    brand:"samsung"
    category:"anroid"
    __manufacturing cost:50000
    __selling price:60000
    __stock quantity:5
    