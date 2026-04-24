print(True and True)
print(2==2 and 1>=1)

print("Test"=="hello" and True)

logged_in= False
print(not(logged_in))

if (2==2):
    print("i am yogisha")
    print("im from kirtipur")
else:
    print("this is not else")

gpa = 5
if(gpa<0 or gpa>4):
    print("this is invalid")
else:
    print("this is valid")

gpa=3.0
if(gpa>3.6 and gpa<4):
    print("you got A+")
elif(gpa>2.8 and gpa<3.5):
    if gpa<3.5:
        print("good")
    elif gpa>2.8:
        print("okayish")    
    print("you got B+")
elif(gpa>2.0 and gpa<2.7):
    print("you got c+")        
else:
    print("fail")


gender="f"
if gender == "f":
    print("female")
else:
     print("male")

data = "female" if gender =="f" else "male"
print(data)
