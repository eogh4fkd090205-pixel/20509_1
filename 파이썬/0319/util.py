def vendingmachine(money):
    print("자판기를 이용하러 오셨군요, 잘왔습니다!")

    choice = input("메뉴 번호를 선택하세요 (1~4): ")

    if choice == "1":
        name = "콜라"
        price = 1000
    elif choice == "2":
        name = "사이다"
        price = 1000
    elif choice == "3":
        name = "커피"
        price = 1500
    elif choice == "4":
        name = "생수"
        price = 800
    else:
        print("잘못된 메뉴 선택입니다.")
        return

    if money >= price:
        change = money - price
        print(f"여기, {name}입니다.")
        print(f"잔돈은 {change}원입니다.")
    else:
        print("돈이 부족합니다.")


if __name__ == "__main__":
    money = int(input("돈을 넣어주세요: "))
    vendingmachine(money)