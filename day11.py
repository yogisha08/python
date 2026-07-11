def user_info(**data):
    print(type(data))
    print(data)
    print(data.get('lname'))
    return data

user_info(lname="maharjan",fname="yogisha", age=21)


def filter_even(**data):
    even=[]
    for i in data.values():
        if i%2==0:
            even.append(i)
    return even
print(filter_even(a=1,b=2,c=3,d=7))

def info(a,*args,**kwargs):
    print(a)
    print(args)
    print(kwargs)

info("hello","what",1,2,3, fname="yogisha",age=12)    

#by print
def analyze(*args,**kwargs):
    if kwargs.get('show_max'):
        max_num=max(args)
        print("max value")

    if kwargs.get('show_avg'):
        print("display avg",sum(args)/len(args))

    if kwargs.get('show_min'):
        print("display min",min(args))

analyze(4,77,2,9,show_max=True,show_avg=True,show_min=False)

#by return


        
