
def avg():
    state = True
    value = 0
    nums = []
    sum = 0
    result = 0
    while state == True:
        value = input("숫자를 입력하세요. 끝내려면 finish를 입력하세요 : ")
        if value == "finish":
            state = False
        else:
            try:
                nums.append(int(value))
            except:
                return "잘못 입력하셨습니다.(finish 또는 int 자료형만 입력 가능)"
    for i in range(0, int(len(nums))):
        try:
            sum += nums[i]
        except:
            break
    try:    
        result = sum/int(len(nums))
        return "평균 :", result
    except:
        return "평균 :", result

if __name__ == "main":
    print(avg())