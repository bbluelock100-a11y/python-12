def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mult(a, b):
    return a * b

def div(a, b):
    return a / b

print("a. Add , b. substract, c.multiply, d.divide")
ch = input("please enter choice:")
n1 = int(input("enter num1: "))
n2 = int(input("enter num2:"))

if ch == "a":
    print("sum", add(n1, n2))
elif ch == 'b':
    print("Sub:", sub(n1, n2))
elif ch == 'c':
    print("product:", mult(n1, n2))
elif ch == 'd':
    print("Division:", div(n1, n2))
else:
    print("INVALID")
