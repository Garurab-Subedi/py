# booleans represent one of two values: True or False 

print(10 > 9)
print(10 == 9)
print(10 < 9)

a = 200
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")

print(bool("Hello"))
print(bool(15))

x = "Hello"
y = 15

print(bool(x))
print(bool(y))
bool(["apple", "cherry", "banana"])

# one more value, or object in thus case, evalute to False, and that is if you have an object that is made from with a __len__ function that return 0 or false 
class myclass():
  def __len__(self):
    return 0 

myobj = myclass()
print(bool(myobj))

# Function can Return a Boolean 
def myFunction():
  return True
print(myFunction())
  
def myFunction():
  return False
if myFunction():
  print("Yes")
else:
  print("No")

# Python also have a buit in function like isinstance() function, it use to determine if an object is of certain data type 
a = 200
print(isinstance(x, int))