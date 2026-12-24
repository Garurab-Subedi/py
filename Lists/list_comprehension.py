# it offers a shorter syntax when you want to create a new list based on the values of an existing list 
# Example - Based on a list of fruits, ypu want a new list, containing only the frutis with the letter "a" in the name 


fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newFruist = []

for x in fruits:
    if "a" in x:
        newFruist.append(x)
print(newFruist)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if x != "apple"]
print(newlist)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in range(10)]
print(newlist)


fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in range(10) if x < 5]
newlist = [x.upper() for x in fruits]
newlist = ['hello' for x in fruits]
newlist = [x if x != "banana" else "orange" for x in fruits]
print(newlist)
