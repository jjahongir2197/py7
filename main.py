class Calculator:

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        if b == 0:
            return "Error"
        return a / b


calc = Calculator()

a = int(input("a: "))
b = int(input("b: "))

print("Add:", calc.add(a,b))
print("Sub:", calc.sub(a,b))
print("Mul:", calc.mul(a,b))
print("Div:", calc.div(a,b))
