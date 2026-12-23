#1. String Concatention
# - it's combine two string you can use the + operator 

# Merge a and b into varibale c
a = "Hello"
b = "World"
c = a + b 
print(c)

a = "Hello"
b = "World"
c = a + " " +b # it bring the space between them
print(c)

#2. String Format 
# age = 36
# #This will produce an error:
# txt = "My name is John, I am" + age 
# print(txt)

# - but we can combine string and integer by using f-string or the format() method 
age = 36
txt = f"My name is John, I am {age}" 
print(txt)

price = 59
txt = f"The price is {price} dollars"
print(txt)

price = 59
txt = f"The price is {20 * 59} dollars" # - Display price with decimal 
print(txt)


# 3. Escape Characters
txt = "We are the so-called \"Vikings\" from the north."
print(txt)