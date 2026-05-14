# 뭐가 친구에게 주고싶은 기능을 만들어보자
import random
import os

def set_clear():
    os.system("cls")
    print("-------------------")

def hands_up():
    set_clear() #화면 클리어
    msg = ["네 선생님! 제가 해보겠습니다.",
           "오늘 결석입니다.",
           "지금 가고 있습니다.",
           "선생님 어디계신가요?",
           "오늘 청소 담당입니다.",
           "아니요. 아직 도착하지 않았습니다."]
    
    answer = random.choice(msg)
    return answer

if __name__ == "__main__" :
    print(hands_up())



# 선생님이 부르면 손드는 기능: handsUP()
# 이름을 넣으면 별명을 정해주는 기능
# 초를 분으로 바꿔주는 기능
# 오늘 급식 알려주는 기능
# 남은 수업 시간 알려주기
# 다양한 인사말로 인사하는 기능
# 오늘 준비물 알려주는 기능 
