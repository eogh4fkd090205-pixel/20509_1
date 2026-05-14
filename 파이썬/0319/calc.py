import calc
import tool

def add(a,b):
    return a+b

def Minus(a,b):
    return a-b

def Multiply(a,b):
    return a*b

def division(a,b):
    if b==0:
        print("0으로 나눌수 없습니다")
    else:
        return a/b

a=int(input("a의 값을 지정하세요"))
b=int(input("b의 값을 지정하세요"))

print(f"{a} + {b} = { calc.add(a,b) }")
print(f"{a} - {b} = { calc.Minus(a,b) }")
print(f"{a} * {b} = { calc.Multiply(a,b) }")
print(f"{a} / {b} = { calc.division(a,b) }")