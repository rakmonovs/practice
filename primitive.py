print("====== NUMBER ======")
# in JAVA< variable is a name of storage location!
# IN PYTHON, variable is a name of reference!


count = 100
count_type = type(count)
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
