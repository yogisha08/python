#loop
# for variable in expression:
   #code block

for i in [1,2,3]:
    print(i)
    print("this is the value of" ,i)

for i in "broadway":
    print(i)
 
a =[1,30,40,55,65]
#only print even number
for i in a:
    if i%2 ==0:
        print(i)

#to print odd number
for i in a:
    if i!=0:
        print(i)

data={
    "name":"broadway",
    "education":True
}
#to print value only
for i in data:
    print(data[i])

print(f'key={i}, value={data[i]}')

for i in data.keys():
    print(i)


for i in data.values():
    print(i)

#using range to print dherai datas at once
for i in range(1,100,1):
    print(i)
#to go backwards
for i in range(100,1,-1):
    print(i)

#to print list in serially
even=[]
odd=[]

for i in range(1,20,1):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)

print(even)
print(odd)

#to stop a code
for i in range(1,10,1):
    if i==3:
        break
    print(i)

#to skip a value
for i in range(1,10,1):
    if i==3 or i==8:
        continue
    print(i)
print("-------------------") 
#only to print string
data=[1,"hello",1.5,"abc",2,5.5]
for i in data:
    if isinstance(i,str):
        print(i)


#by using continue
data=[1,"hello",1.5,"abc",2,5.5]
for i in data:
    if not isinstance(i,str):
        continue
        print(i)

#neste, for loop
for i in range(1,6,1):
    for j in range(6,11,1):
        print(i,j)


data={
    "name":"broadway",
    "education":True
}

for key,value in data.items():
    print(key,value)

print(data.items())

#enumerate(returns a index and data )

data=[1,"hello",5,1.4,"issss"]
for index,data in enumerate(data):
    print(index,data)

 #to print serially
 print(index+1,data) 