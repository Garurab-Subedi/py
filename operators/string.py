# string
print("hello")
print('hello')

print ("it's my day")
print ("She is my wife")

a = "dad"
print(a)

# using multiple line 
a = """LoremLorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)

# String are arrays 
a = "hello baby" 
print(a[1]) # sqaure brackets can be used to access the elememt of string 

# Looping through String 
for x in "banana":
    print(x) # since string are the arrays, so we can loops throught the character of string  with for loop 


for x in "banana":
    print(len(x)) 


# this check the string wheather the text is in varibale or not 
txt = "The best things in life are free!"
print("free" in txt) # it gives result on bool or you may print as you want 

txt = "The best things in life are free!"
if "free" in txt:
  print("Yes, 'free' is present.")

# check if not 
txt = "The best things in life are free!"
print("expensive" not in txt)


txt = "The best things in life are free!"
if "expensive" not in txt:
    print("expensive is absent")


