#error handling

try:
    a=10
    print(a/0)
except NameError as e:
    print(e)
except TypeError as message:
    print(message)
#except Exception as e:
    #print(e)
except:
    print("something went wrong")
finally:
    print("program completed")    


#practice
try:
    data=int (input("enter a number"))
    print(data)
    a=[1,2,3,4,5,6]
    print(a[10])
except IndexError as e:
    print(e)

except ValueError as e:
    print("Enter value should be int")    

#file handling
#read
f = open('games.py','r')
print(f.read())
f.close()

#check for non existing file
#f=open('test.txt','r') error aaucha
#print(f.read())

#write (it overrides the exisiting code)
#f=open('test.txt','w')
#f.write("broadway")
#f.close()

#append(adds in the existing code)
f=open('test.txt','a')
f.write("broadway")
f.close()
    
#with command
with open('games.py','r') as f:
    print(f.read())

with open('games.py','w') as f:
    f.write("uuu")

with open('games.py','a') as f:
    f.write("gf")
    
import csv
#csv
with open('data.csv','r') as f:
    data=csv.reader(f)
    for i in data:
        print(i) 

import csv
#append in csv
data=[['5','ram','eee','5555']]
with open('data.csv','a',newline="") as f:
    result=csv.writer(f)
    result.writerows(data)     

#polymorphisim(nam ek kam dherai)
a="yogisha"
print(len(a))

a=[1,2,3,4,5,6]
print(len(a))

a={
    "name":"yogisha",
    "class":12
}
print(len(a))

