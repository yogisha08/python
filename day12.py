#recursion
def fact (n):
    if n==1 or n==0:
         return 1
    else:
        return n * fact(n-1)

print(fact(6))

#class
class Math():
    a=10
    b=11

    def add(self):
        return self.a + self.b

    def sub(self):
        return self.a-self.b

    def result(self):
        return{
            "add":self.add(),
            "sub":self.sub()

        }       

obj =Math()
print(obj.result())


#class ko attribute banauney tarika
class Test():
    name="yogisha"
    address="kirtipur"

    def display_age(self):
        self.age=21
        return f'age is {self.age}'

obj=Test()
obj.display_age()
print(obj.age)


class Test():
    name="yogisha"
    address="kirtipur"

    def set_age(self,age):
        self.age=age
        return f'age is {self.age}'
    def display(self):
        return{
            "name":self.name,
            "address":self.address,
            "age":self.age
        }


obj=Test()
obj.set_age(45)
print(obj.display())
print(obj.age)


class BankAccount():
    account_holder="yogisha"
    balance=112355

    def deposit(self):
        self.deposit=3000
        return f'deposit is {self.deposit}'

    def withdraw(self):
        self.withdraw=5000
        return f'withdraw is {self.withdraw}'    


