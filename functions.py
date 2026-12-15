''' FUNCTIONS 
[1] DEFINE VS CALL 
[2] PARAMETR VS ARGUMENT
[3] KEYWORD & DEFAULT ARGUMENTS
[4] SCOPE 
'''

print("===== DEFINE  vs CALL =====")
# build in function >print() type()
# Function - reusable block of code!
# Blocks in JAVA is like {}, but With  Python we use INDENTATION


# DEFINE

# def greet(a):
#     print(f"How u doing, {a}")


# # CALL - execute
# greet('JACK')


#  define
def greet(c):
    print(f"Hey u good, {c}")


def greeting(b):
    print("greeting is executed")
    return f"helooooooo {b}"


# call

result1 = greet("MAX")
print("result1:", result1)

result2 = greeting("John")
print("result2", result2)
