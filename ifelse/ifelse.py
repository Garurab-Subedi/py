# it is conditions and if statements 

# equals a == b
# noteuqls a != b
# less than a < b 
# greater than a > b
# less than or equale to a <= b
# greater than or equale to a >= b

a = 33
b = 200
if b > a:
  print("b is greater than a")

number = 15
if number > 0:
  print("The number is positive")

# use varibles in condition 
is_logged_in = True
if is_logged_in:
  print("login")

#elif
a = 33
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")

score = 75

if score >= 90:
  print("Grade: A")
elif score >= 80:
  print("Grade: B")
elif score >= 70:
  print("Grade: C")
elif score >= 60:
  print("Grade: D")

# Nested loop 
age = 25 
has_license = True

if age >= 18:
  if has_license:
    print("you can drive")
  else:
    print("you need a license")
else:
  print("you are not eligible")

score = 85
attendance = 90
submitted = True

if score >= 60:
  if attendance >= 80:
    if submitted:
      print("Pass with good standing")
    else:
      print("Pass but missing assignment")
  else:
    print("Pass but low attendance")
else:
  print("Fail")

# pass statement - it statement cannot be empty but if you for some reshave have an if statement with no content, put pass statement to avoid getting error 
a = 33
b = 200

if b > a:
  pass


# match statement - it selects one of many code blocks to be executed 
day = 4
match day:
  case 1:
    print("Monday")
  case 2:
    print("Tuesday")
  case 3:
    print("Wednesday")
  case 4:
    print("Thursday")
  case 5:
    print("Friday")
  case 6:
    print("Saturday")
  case 7:
    print("Sunday")

day = 4
match day:
  case 6:
    print("Today is Saturday")
  case 7:
    print("Today is Sunday")
  case _:
    print("Looking forward to the Weekend")

month = 5
day = 4
match day:
  case 1 | 2 | 3 | 4 | 5 if month == 4:
    print("A weekday in April")
  case 1 | 2 | 3 | 4 | 5 if month == 5:
    print("A weekday in May")
  case _:
    print("No match")
