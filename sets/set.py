mysets = {"apple", "banana", 'cherry'} # this is set 
# it used to store the multiple items in a single varibles 
print(mysets)

thisset = {"apple", "banana", "cherry", "apple"}
print(thisset)

# in set true is consider as the value 1 and false value consider as the 0 
thisset = {"apple", "banana", "cherry", True, 1, 2}
print(thisset)

set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}

# 2. Acess the set - you cannot access the set by index 
# but you can access by using for lopp and ask if a specified value is present is a set by using the in keyword 

thisset = {"apple", "banana", "cherry", "apple"}
for x in thisset:
    print(x)

thisset = {"apple", "banana", "cherry"}
print("banana" in thisset)

thisset = {"apple", "banana", "cherry"}
print("banana" not in thisset)

# you can add the items on the set but you cannot change it
# add set 
thisset = {"apple", "banana", "cherry"}
thisset.add("orange")
print(thisset)

# here you have to iterable means you can change the set into list and update 
thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]

thisset.update(mylist)
print(thisset)

thisset = {"apple", "banana", "cherry"}
thisset.remove("banana")
print(thisset)

thisset = {"apple", "banana", "cherry"}
thisset.discard("banana")
print(thisset)


