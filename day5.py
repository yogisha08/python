data={
    "name":"yogisha",
    "age":21,
    "numbner":2222222,
    "address":"kirtipur",
}
print(data)
print(type(data))
print(len(data))

print(data["address"])
print(data["name"])

data["address"]="nepal"
data["number"]=9847362663
data["food"]="pizza"
print(data)

#update(to store in bulk)
data.update({
    "name":"sulav",
    "age":40,
    "drink":"coke",
    "number":555555,
})
print(data)

data2={
    "name":"yogisha",
    "phone":[123,456]
}
print(data2["phone"][0])

#ways to remove 

#del
del data["age"]
print(data)

#pop
result=data.pop("name")
print(data)
print(result)

#popitem
data.popitem()
print(data)

#clear
data.clear()
print(data)

data={
    "name":"yogisha",
    "age":21,
    "numbner":2222222,
    "address":"kirtipur",
}

print(data.keys())
print(data.values())

print(data.get('ages'))

data={
    "name":"shyam",
    "phone":[
        {
            "type":"NTC",
            "num":9844
        },
        {
            "type":"ncell",
            "num":980
        },
    ]
}

#output
'''
Ram NTC number is 9844
Ram NCell number is 980

'''

print(data['name'], data['phone'][0]['type'],"number is" ,data['phone'][0]['num'])
print(data['name'], data['phone'][1]['type'],"number is" ,data['phone'][1]['num'])

a = 1
print(f"This is {a} {1+1}  hello world")

print(f"{data['name']} {data['phone'][0]['type']} number is {data['phone'][0]['num']}")


