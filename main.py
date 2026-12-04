import sys
import json
from common import validate_int, quote, sum_values

print("매출 관리 프로그램")
print("수업 시간: ", 60)
print(sys.executable)

def profile(**kwargs):
    print(kwargs)

x, y = (10, 20)

print(x)
print(y)

while True:
    print("\n===== 메뉴 =====")
    print("1. 프로필")
    print("2. 주문")
    print("3. 상품 정렬")
    print("4. 상품 비교")
    print("5. 정산")
    print("6. 합계")
    print("0. 종료")

    menu = input("메뉴 선택: ")

    if menu == "1":
        profile(name="정세은", member=True)

    elif menu == "2":
        name = input("이름: ").strip()
        is_member = input("회원 여부 (y/n): ") == "y"
        product = input("상품명: ").split(",")

        try:
            quantity = validate_int(input("수량: "))
            total = quantity * 8000

            if total >= 30000 and is_member:
                shipping = 0
            else:
                shipping = 3000

            print("이름:", name)
            print("상품:", products)
            print("상품 금액:", total)
            print("배송비:", shipping)
            print("최종 금액:", quote(8000, quantity, shipping))

        except ValueError as e:
            print(e)

    elif menu == "3":
        products = {
            "콘칩": 3000,
            "빼빼로" : 4000,
            "포카칩" : 5000,
            "쫀득쿠키칩": 6000
        }

        items = sorted(products.items(), key=lambda item: item[1], reverse=True)

        print("최고가:", items[0])
        print("최저가:", items[-1])
        print("추천 TOP 3:", items[:3])

    elif menu == "4":
        owned = {"콘칩", "빼빼로", "포카칩"}
        interest = {"포카칩", "쫀득쿠키칩"}

        print(sorted(owned & interest))
        print(sorted(owned - interest))
        print(sorted(owned | interest))

    elif menu == "5":
        quantity = [1,2,0,-1,3]
        amount = [q * 8000 for q in quantity if q > 0]

        report = {
            str(i+1): amount[i]
            for i in range(len(amount))
        }

        data = json.dumps(report, ensure_ascii=False)
        print(data)

    elif menu == "6":
        print(sum_values(1000, 2000, 3000))

    elif menu == "0":
        print("프로그램 종료")
        break

    else:
        print("잘못된 메뉴 선택")
