# we can lopp through the tuple items by using for loop 

x = ("apple", "banana", "cherry")
for thistuple in x:
    print(thistuple)

thistuple = ("apple", "banana", "cherry")
for i in range(len(thistuple)):
  print(thistuple[i])


thistuple = ("apple", "banana", "cherry")
i = 0
while i < len(thistuple):
  print(thistuple[i])
  i = i + 1
