import util00
import util09
import util10
import util11
# import util12
# import util14
# import util15
# import util16


def main():
    print("1. 손들기")
    print("2. 성적 계산")
    print("3. 친구 이름")
    print("4. 문자열 섞기")

    choice = input("선택: ")

    if choice == "1":
        print(util00.hands_up())

    elif choice == "2":
        scores = [85, 90, 78]
        avg, grade = util09.calculate_grade(scores)
        print(avg, grade)

    elif choice == "3":
        print(util10.get_classmate(1))

    elif choice == "4":
        print(util11.shuffle_text("hello"))

    else:
        print("잘못된 선택")


if __name__ == "__main__":
    main()