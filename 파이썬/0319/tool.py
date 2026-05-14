import os
os.system("cls")

def hello(name):
    print(f"{name}님 안녕?")

def get_max(a,b):
    return max(a,b)

def set_clear():
    os.system("cls")
    print("----------------------------------------")


if __name__ ==" __main__": 
    set_clear()
    hello("경화")
    print(max(3,5))
    print(get_max(3,5))