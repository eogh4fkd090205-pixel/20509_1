# 뭔가 친구에게 주고싶은 기능을 만들어보자
import os
import random

def set_clear():
    os.system("cls")
    print("--------------------")
def AC(cl,num):
    set_clear()
    classmate = [[],["원대호","이윤우","이지민","장주영","주윤서","최지수","최희섭","한서진"]]
    return classmate[cl][num]

#출력
if __name__ == "__main__":
    print(f"{AC(1,random.randint(0,7))}")