class Calc:
    def __init__(self, i1, i2):
        self.i1 = i1
        self.i2 = i2
    def summ(self):
        return self.i1 + self.i2
    def sub(self):
        return self.i1 - self.i2
    def mult(self):
        return self.i1 * self.i2
    def div(self):
        if self.i2 == 0:
            print("You cannot divide by 0")
            return 
        else:
            return self.i1 / self.i2
    

print("enter num 1")
a = int(input())
print("enter num 2")
b = int(input())
print("enter operation")
op = str(input())

res = Calc(a, b)
if op == "+":
        print(res.summ())
elif op == "-":
        print(res.sub())
elif op == "*":
        print(res.mult())
elif op not in ["+", "-", "*", "/"]:
        print("No such operation")
else:
        print(res.div())


