import random
def handsUP():
   hi=["안녕하세요!",
        "Hello",
          "Bonjour", 
          "Guten Tag"]
   
   answer=random.choice(hi)
   return answer

if __name__ == "__main__" :
   print(handsUP())