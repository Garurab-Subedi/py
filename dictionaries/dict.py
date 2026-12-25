# Dict are used to store data values in kay:value pairs 
# it is collection which is ordered, chanageable and do not allow duplicates 

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "colors": ["red", "white", "blue"]
}
print(thisdict)

# dict are changeable, meaning that we can change, add or remove items after the dictionary has been created
print(len(thisdict))

# it is also possible to use the dict() constructor to make a dictionary 
thisdict = dict(name = "John", age = 36, country = "Norway")
print(thisdict)