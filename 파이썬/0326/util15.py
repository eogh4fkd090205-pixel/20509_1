#친구에게 주고싶은 기능들을 만들어보자

from random import *;
import time;
import os
ab = [0,0,0,0]
def random(num = 1):
    os.system("cls")
    for i in range(1,4):
        time.sleep(1)
        print(".")
    time.sleep(1)
    for i in range(num):
        time.sleep(0.2)
        a = randint(1, 100)
        if(a <= 60):
            print("기본")
            ab[0] += 1 
        elif(a <= 85):
            print("레어")
            ab[1] += 1 
        elif(a <= 95):
            print("에픽")
            ab[2] += 1 
        elif(a <= 100):
            print("!!전설!!")
            ab[3] += 1 
    time.sleep(0.5)
    print(f"기본 : {ab[0]}, 레어 : {ab[1]} 에픽 : {ab[2]} 전설 : {ab[3]}")
    
if __name__ == "__main__":
    random(10) #개수 입력시 뽑기 횟수