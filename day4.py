a=input("Enter a number")
b=input("Enter second number")
print(float(a)+float(b))

print("user enter",a)

a=12
print(type(a))

a="12"
print(str(a))

#print("--------------List-------")

a=[1,2,3,4,5]

print(type(a))
data=["hello",1,True,1.5]
print(data)

print(data[2])
print(data[-1])

print(len(data))

#slicing

teachers = ['Nasir','Ram','sita','hari','shyam','yogisha']
print(teachers[2:5])
print(teachers[0:5])
print(teachers[:])

#types to change data in List

#append imp (stores the values at the end)

a=[1,2,3]
a.append(5)
a.append(6)
print(a)

item=[]
item.append(12)
item.append(13)
print(item)

#insert (inserts value in a position chosen)
teachers=['ram','hari','sita','gita']
teachers.insert(1,"hari")
print(teachers)
teachers.insert(100,"test")
print(teachers)

#extend(imp) (combines both variable without changing the variable)

a=[1,2,3]
b=[5,6,7]
b.extend(a)
a.extend(b)
print(a)
print(b)

#concat (combines both variable and changes the variable)

a=[1,2,3]
b=[5,6,7]
c=a+b
print(c)
print(a,b)

#to delete in list

#del
data=[1,2,3,4]
del data[0]
print(data)

#pop
data.pop()
print(data)

remove_data= data.pop() #data can be stored after removal
print(data)
print(remove_data)

#item=[]
#item.pop()
#print(item) (will show error)

#remove
a=[1,2,3,4,5]
a.remove(4)
#a.remove(20) error case
a=[1,1,2,2,3,4]
a.remove(2)
print(a)

#clear
data=['ram','sita','hari','khusi']
data.clear()
print(data)



#nested list
b=[1,2,3,4,5,6, [1,2,3]]
print(len(b))
print(b[-1][1])
