class Student:
    def __init__(self,name, age , hp ):
        self.name = name
        self.age = age
        self.hp = hp
    def hello (self):
        print(f"이름:{self.name} 나이: {self.age} 전화번호:{self.hp}  ")
wondaeho =Student("원대호","17살","01034965020")
wondaeho.hello()

print("원대호의 전화번호",wondaeho.hp)

class Car:
    def __init__(self, name, color , speed=0):
        self.name = name
        self.color = color
        self.speed = speed

    def drive(self):
        print(self.name, "주행 시작")

    def speedUP(self, speed):
        self.speed += speed
        if self.speed <=0:
            self.spped = 0
            print("주행정지")
        print("현재 속도:", self.speed)


sonata = Car("현대 소나타", "파랑")
sonata.drive()
sonata.speedUP(10)
sonata.speedUP(40)
sonata.speedUP(30)
sonata.speedUP(-80)
