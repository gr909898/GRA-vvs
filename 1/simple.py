print("enter num 1")
a = int(input())
print("enter num 2")
b = int(input())
print("enter operation")
op = str(input())

if op == "+":
    print(a+b)
elif op == "-":
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "/" and b == 0:
    print("You cannot divide by 0")
elif op not in ["+", "-", "*", "/"]:
    print("No such operation")
else:
    print(a/b)
