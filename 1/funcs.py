def summ(i1, i2):
    return (i1+i2)
def sub(i1, i2):
    return (i1-i2)
def mult(i1, i2):
    return (i1*i2)
def div(i1, i2):
    return (i1/i2)

print("enter num 1")
a = int(input())
print("enter num 2")
b = int(input())
print("enter operation")
op = str(input())

if op == "+":
    print(summ(a, b))
elif op == "-":
    print(sub(a, b))
elif op == "*":
    print(mult(a, b))
elif op == "/" and b == 0:
    print("You cannot divide by 0")
elif op not in ["+", "-", "*", "/"]:
    print("No such operation")
else:
    print(div(a, b))
