# we can access item of a dictionary by refering to its key name, inside square brackets 
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
# this is will get or extract specific keys value
x = thisdict["model"]
print(x)
x = thisdict.get("brand")
print(x)

# keys() - this method will return a list of all the keys
x = thisdict.keys()
print(x)

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964  
}

x = car.keys()
print(x)

car["color"] = "white"
print(x)


# values - this method will return a list of all the values 
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964  
}

x = car.values()
print(x)

car["color"] = "white"
print(x)

#items() - it will return each item in a dictionary, as tuples in as list 
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.items()

print(x) #before the change

car["year"] = 2020

print(x) #after the change


car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

for x in car.values():
    print(x) #before the change

car["year"] = 2020

print(x) #after the change

