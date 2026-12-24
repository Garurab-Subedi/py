# list are used to store multiple items in a single variable
# list are 4 built-in data types where python used to store collection of data, the other 3 are Tuple,set and Dictionary

thislist = ["apple", "banana", "cherry"]
print(thislist)

# list items are orderd, changeable and allow duplicate values.
 # it fist start with index [0] and second index stert with [1]


thislist = ["apple", "banana", "cherry", "apple", "cherry"] # allows duplicate value because list can have items will tha same value 

print(thislist)

thislist = ["apple", "banana", "cherry", "apple", "cherry"]
print(len(thislist))

thislist = ["apple", "banana", "cherry", "apple", "cherry"]
print(type(thislist))

# list constructor
thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist)


# Acess limit list 
thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist[1])
print(thislist[-1])
print(thislist[2:5])

#change list item 
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"
print(thislist)

#inset item - it insert item at a specified index
thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)

# add item in list
thislist = ["apple", "banana", "cherry"]
thislist.append("watermelon")
print(thislist)

# extend 
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

# remove item 
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.remove("banana")
print(thislist)

# remove second item 
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
tropical.pop(1)
print(thislist)



