# Slicing string can return a range if characters by using slice syntax and you can start from the fist index and the end index 

b = "Hello world"
print(b[1:7])
print(b[:5])
print(b[-7:-1])


# Modify String 
# Upper() - it return the string in upper case
a = "Hello sir"
print(a.upper())

# Lower() - it return the string in lower case
a = "Hello sir"
print(a.lower())

#strip() - this method removes any whitespace from the begining to the end 
a = "  Hello madam"
print(a.strip())

# replace() - this method replace a string with another string
a = "Hello word"
print(a.replace("H", "j"))

# split() - method splits the string into substrings if it finds instances of the separator
a = "Hello, word"
print(a.split(","))