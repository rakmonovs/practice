''' FUNCTIONS 
[1] DEFINE VS CALL 
[2] PARAMETR VS ARGUMENT
[3] KEYWORD & DEFAULT ARGUMENTS
[4] SCOPE 
'''

print("===== DEFINE  vs CALL =====")
# build in function >print() type()
# Function - reusable block of code!
#  Blocks in JAVA is like {}, but With  Python we use INDENTATION


# DEFINE

def greet(a):
    print(f"How u doing, {a}")


# CALL - execute
greet('JACK')


#  define > bunda biz paremetrlardan foydalanamiz
def greet(c):
    print(f"Hey u good, {c}")


def greeting(b):
    print("greeting is executed")
    return f"helooooooo {b}"


# call > bunda biz argumentlardan foydalanamiz..

result1 = greet("MAX")
print("result1:", result1)

result2 = greeting("John")
print("result2", result2)


# print("=====  KEYWORD & DEFAULT ARGUMENTS  =====")


# Define
def give_greet(name, age):
    print("give_greet is executed")
    return f"Hi {name}, my name is Martin, I am  {age} years old"


# Call
result3 = give_greet("Jack", 24)
print("result3:", result3)  # oddiy argument

result4 = give_greet(name="Adam", age=26)
print("result4:", result4)  # keyword argument


print("=====  SCOPE  =====")

d = 10  # 3


def calculate(e, d):  # 2
    f = d * e  # 1
    print(f"the f valu: {f}")


# call
calculate(7, 3)

#  buyeda brinchi block  ichidan izlayaptoi kegin esaa
# parametrdan va undaham topa olmasa tshqaridan topar ekan
