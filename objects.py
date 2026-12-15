''' OBJECTS
[1] What is object  
[2] Itreable objects & Range 
[3] DICTIONARY
[4] ERROR handling system
'''

'''
OBJECTS
(1) What is object
(2) Iterable objects & RANGE
(3) DICTIONARY
(4) Error handling system
'''

from math import ceil
import array  # package/module
import math   # package

print("===== What is object =====")
# An object has state and method properties.
# Everything is object in Python!
print(type('Hello World!'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))
# Paradigm > Functional Programming & OOP
# OOP 4 CONCEPTS > Abstraction | Encapsulation | Inheritance
result1 = math.ceil(97.7)  # CALL
print("result1:", result1)

result2 = ceil(98.7)
print("result2:", result2)
