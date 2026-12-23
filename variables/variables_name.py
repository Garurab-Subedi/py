


## Asigin single varibales 
myvar = "Computer"
my_name = 'Keyboard'

print(myvar)
print(my_name)
print(type(myvar))

## Assiging multiple varibles - Here we can assign one value to multiple 
a, b, c = "orange", "mango", "banana"

print(a)
print(b)

a = b = c = "banana"
print(c)

## we can also unpack the variables on one value
fruits = ['apple','banana','cheery']
x,y,z = fruits 
print(x)
print(y)
print(z)

# another variable is output varibles 
x = "Python is awesome"
print (x)

x = 'mango'
y = 'banana'
print(x, y)


# x = 1
# y = "banana"
# print (x + y ). this error in the python because string and the int won't work with this operator, only use (x , y)

## Global variables - this is created outside of a function 

x = "awesome" ## varibale is created outside the function

def myfun():
    print("Python is " + x)

myfun()

## let created the same on inside the function 
def fun():
    g = "awesome"
    print("Python is " + g)

myfun()

# print("Python is " + g) - this won't give the answer because the varibale we assign is inside the function, where it works only iside of it 



