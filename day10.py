def test(*data):
    total=0
    for i in data:
        total=total+i

    return total

print(test(1,2)) 
print(test(1,2,3))
print(test())

def test(*data):
    print(data)



test(1,2,"testing")

test(1,2,3)

test()

test(1)



def sum_data(*args):
    total_num = 0
    for i in args:
        total_num = total_num + i
    return total_num


print(sum_data())
print(sum_data(1,2,3,3,4))
print(sum_data(1211,121,12,21,1,12,21,12,12,21,12,12,21,12,12,12))
print(sum_data(1))




'''. Write a function count_even(*args) that counts how many even numbers are passed. '''

def count_even(*args):
    count = 0
    for i in args:
        if i %2==0:
            count = count + 1
    return count



print(count_even(1,2,3,4,4,4,4,4,4,4,4))