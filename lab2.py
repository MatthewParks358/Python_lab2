import math
# note for Trevor: the lab instructions didn't say to import math until part 2, but math.pi is
# needed to calculate the area of a circle in part 1, so that might confuse some students into
# thinking that importing math is not necessary by part 1. (which it is)

# PART1

name = "Matthew"
age = 19
height = 5.5
favorite_color = "Yes" # I don't really have much of a favorite color

print(name)
print(age)
print(height)
print(favorite_color)

print(name, age, height, favorite_color)

print(f"Hi I'm {name}, I'm {age} years old. What's my favorite color? {favorite_color}.")

print(f"""
    Name: {name}
    Age: {age}
    Height: {height}
    Favorite_color: {favorite_color}
""")

# PART2
# already imported math

radius = 5
circle_area = math.pi * radius ** 2
print(round(circle_area, 1))

sqrt_of_age = math.sqrt(age)
print(sqrt_of_age)

# I was kind of surprised that the absolute value of these trig functions were almost equal to eachother
sin_of_height = math.sin(height)
cos_of_height = math.cos(height)
print(sin_of_height, cos_of_height)

# PART3

# temporary variable to hold the arithmetic results
result = age
print("age = ", result)

result = age + 5
print("age + 5 = ", result)

result = height - 4
print("height - 4 = ", result)

result = age * height
print("age * height = ", result)

result = height / 2
print("height / 2 = ", result)

result = height // 2
print("height // 2 = ", result)

result = age % 3
print("age % 3 = ", result)

result = age ** 2
print("age ** 2 = ", result)

# Bitwise operators because I'm bored, and using these operators makes me feel smarter than I actually am.

# before = 0001 0011
# after  = 0100 1100
result = age << 2
print("age << 2 = ", result)

# before = 0001 0011
# after  = 0000 0100
result = age >> 2
print("age >> 2 = ", result)

# 25     = 0001 1001
# age    = 0001 0011
# result = 0001 0001
result = age & 25
print("age & 25 = ", result)

# 25     = 0001 1001
# age    = 0001 0011
# result = 0001 1011
result = age | 25
print("age | 25 = ", result)

# 25     = 0001 1001
# age    = 0001 0011
# result = 0000 1010
result = age ^ 25
print("age ^ 25 = ", result)

# PART4

# Execution pauses on this line until the user enters something
# Note: if the user types anything other than a number then the program crashes, I know how to fix that,
# but that is way out of scope for this lab, so I'm leaving it the way it is.
fahrenheit = input("Enter temperature in fahrenheit:")

# Actual conversion
celsius = (float(fahrenheit) - 32) / 1.8

# Reformating the numbers to "look good" on the screen
celsius = str(round(celsius, 2)) + "°c"
fahrenheit = str(fahrenheit) + "°f"

print(fahrenheit, "=", celsius)