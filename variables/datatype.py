x = "Hello word" # string
x = 2 # int
x = 2.011 # float
x = 1j # complex
x = ["apple", "banana", "orange"] # list 
x = ("apple","apple", "banana", "orange")# tuple
x = range(6) # range 
x = {"fruit" : "banana", "orange" : 3} # dict

x = {"fruit", "banana", "orange"} # set 
x = frozenset({"fruit", "banana", "orange"}) # frozen set
x = True # bol
x = b"hello" # bytes
x = memoryview(bytes(5)) # memoryview
x = None # NoneType

print(type(x))


# python does not have the random() function to make the random number but it has a built-in module called random that can be 
# used to make random number 
import random 

print(random.randrange(1, 10))