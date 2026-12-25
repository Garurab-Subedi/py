# once tuple is created it cannot be changes but we can convert the tuple into list, change the list, and convert the list back into a tuple 
x = ("banana", "apple", "orange")
y = list(x)

y[1] = "kiwi"
x = tuple(y)
print(x)

# tuple cannot be add on it so same has it we convert it on the list and than add there and convert again it on the tuple 
x = ("banana", "apple", "cherry")
y = list(x)

y.append("orange")
x = tuple(y)
print(x)

# add tuple to tuple
thistuple = ("apple", "banana", "cherry")
y = ("orange",)

thistuple += y 
print(thistuple)

#remove tuple
x = ("banana", "apple", "cherry")
y = list(x)

y.remove("apple")
x = tuple(y)
print(x)

# # del 
# thistuple = ("apple", "banana", "cherry")
# del thistuple
# print(thistuple) 


# 2. Unpacking tuple - this means we can allowed to extract values to back into varibles 
fruits = ("apple", "banana", "cherry")

(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)



fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, *yellow, red) = fruits
print(green)
print(yellow)
print(red)

fruits = ("apple", "mango", "papaya", "pineapple", "cherry")

(green, *tropic, red) = fruits

print(green)
print(tropic)
print(red)

