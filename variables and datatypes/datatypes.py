#numeric= int, float, complex
#string= character words text
#boolean= True or False
#sequence= list, tuple, range
#mapping= dict
#set= set, frozenset
#binary= bytes
#none= None


# 1. INTEGER (int)
a = 10
b = -25
print("Integer:", a)
print(type(a))

# 2. FLOAT (float)
x = 10.5
y = -5.75
print("Float:", x)
print(type(x))

# 3. COMPLEX (complex)
c = 3 + 5j
print("Complex:", c)
print(type(c))

# 4 STRING (str)
name = "Anshika"
college = "IGDTUW"
print("String:", name)
print(type(name))

# 5 BOOLEAN (bool)
is_student = True
is_working = False
print("Boolean:", is_student)
print(type(is_student))

# 6 LIST (list)
fruits = ["Apple", "Mango", "Banana"]
print("List:", fruits)
print(type(fruits))

# 7 TUPLE (tuple)
colors = ("Red", "Green", "Blue")
print("Tuple:", colors)
print(type(colors))

# 8. SET (set)
numbers = {10, 20, 30, 40}
print("Set:", numbers)
print(type(numbers))

# 9. DICTIONARY (dict)
student = {
    "Name": "Anshika",
    "Age": 17,
    "Course": "B.Tech AI & ML"
}
print("Dictionary:", student)
print(type(student))

# 10. TYPE CONVERSION
num = 10
print("Type Conversion:")
print(float(num))
print(str(num))
print(complex(num))

# 11. CHECKING DATA TYPE
value = 100
print("Checking Data Type:")
print(type(value))

# 12. MULTIPLE VALUES
a = 10
b = 20.5
c = "Python"
print("Multiple Data Types:")
print(type(a))
print(type(b))
print(type(c))