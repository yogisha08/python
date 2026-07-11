#function
def add():
    a=10
    b=11
    c=a+b
    return c 

d=add()   
print(add()) 

#to add multiple data in return
def add():
    a=10
    b=11
    c=a+b
    return c,a,b

d=add()   
print(d) 

#positional arguments
def user_info(fname,lname):
    return f'{fname} and {lname}'

print(user_info("yogisha","maharjan"))
print(user_info("sita","lama"))

#default arguments
def maths(r,pie=3.14):
    area=pie*r**2
    return area

print(maths(7))
print(maths(10))
print(maths(11,4))


def library_fine(days_late,fine_per_day=2,max_fine=100):
    fine=days_late*fine_per_day
    if fine>=max_fine:
        return max_fine
    else:
        return fine

print(library_fine(100,5,200)) 
print(library_fine(10))           
        

# Create a function hotel_booking(guest, nights=1, breakfast=True) that:
# Calculates total hotel cost.
# Adds breakfast charges conditionally.


def hotel_booking(guest,nights=1, breakfast=True):
    per_day_charge = 500
    breakfast_charge = 200
    total_hotel_cost = guest*nights*per_day_charge
    if breakfast:
        breakfast_cost = guest*nights*breakfast_charge
        return total_hotel_cost + breakfast_cost
    else:
        return total_hotel_cost


print(hotel_booking(2,5,False))
print(hotel_booking(2,5,True))

# keyword args


def user_info(fname,lname):
    return f'{fname} and {lname}'

print(user_info("sharma","sudan"))
print(user_info(lname ="sharma", fname="sudan"))
print(user_info(fname="sudan",lname ="sharma"))



def total(a):
    total_num = 0
    for i in a:
        total_num = total_num + i
    return total_num

print(total([1,2,3, "data",4,5]))



