# sort() method will sort the list alphanumerically, ascending by default 

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)

thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)

thislist = [100, 50, 65, 82, 23]
thislist.sort(reverse=True)
print(thislist)


# Costomize Size function 
# we can customixe our own function by using the keyword argument key = function 
# the function will return a number that will be used to sort the list(the lowest number first)

def myfunction(n):
    return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort (key = myfunction)
print(thislist)

# if it is case senstive sort than use str.lower
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)

# another is copy the list 
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)

# another way to make a copy is to use built-in method list()
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)

# make copy list with : slice operator 
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)
