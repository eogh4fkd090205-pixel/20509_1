# 뭐가 친구에게 주고싶은 기능을 만들어 보자
import random

def shuffle_text(a):
    b = list(a)
    random.shuffle(b)
    shuffled_text = ""
    for i in b:
        shuffled_text += i
    
    return shuffled_text


print(shuffle_text("yijimin"))


