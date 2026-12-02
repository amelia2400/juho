import sys
import json

print("project_guide.html")
print("수업시간", 60)
print("실행기", sys.executable)

#------------------------------------------------------------
# 1. 사용자 및 상품 정보 초기화
user_name = "박주호"

owned_items = {"notebook", "pen"}
wish_items = {"book", "pen"}

name = ("notebook", "pen", "book", "signpen")

items = [
    ("notebook", 1000),
    ("pen", 500),
    ("book", 1500),
    ("signpen", 2000)
]

orders = []

#-----------------------------------------------------------
# 2. 기본 함수
def basket_total(*prices):
    return prices


def basket_total1(**prices):
    return prices



# 3. 메뉴별 기능 함수
#-----------------------------------------------------------
# 1번 상품 목록 보기
def products():

    print("[상품 가격이 높은 순서]")

    sorted_items = sorted(items, key=lambda item: item[1], reverse=True)

    for name, price in sorted_items:
        print("상품명:", name, "/단가:", price, "원")
   
    # 리스트 인덱싱
    print("\n[최고가 상품]")
    print("상품명:", sorted_items[0][0])
    print("가격:", sorted_items[0][1], "원")

    # 마지막 상품 확인
    print("\n[마지막 상품]")
    print(sorted_items[-1])

    # 리스트 슬라이싱
    print("\n[추천 TOP 3]")

    top3 = sorted_items[:3]

    for name, price in top3:
        print("상품명:", name, "/ 가격:", price, "원")

def quote(price, quantity, shipping=3000):

    if shipping == 0:
        print("무료배송")
    else:
        print("배송비 3000원")

    return price * quantity + shipping

def sum_values(*args):
    return sum(args)


def profile(**kwargs):
    return kwargs

print(sum_values(3, 5, 7))
print(profile(name="주호", level="basic", rating="Platinum"))

#-----------------------------------------------------------       
# 2번 주문 담기 및 견적 계산

# 2번 주문 담기 및 견적 계산

def order():

    name = input("사용자 이름: ").strip()

    member = input("회원이신가요? (y/n): ").strip().lower()
    is_member = (member == "y")
    print("회원 여부:", is_member)

    # 주문 상품 입력
    product_names = input("주문할 상품(book,pen): ").split(",")

    # 수량 입력
    while True:

        try:
            quantity = int(input("수량: "))

            if quantity <= 0:
                print("1개 이상의 수량을 입력하세요.")
                continue

            break

        except ValueError:
            print("정수를 입력하세요")

    total_prices = []

    # 상품별 가격 확인
    for product_name in product_names:

        product_name = product_name.strip()

        for item, price in items:

            if item == product_name:

                total = price * quantity

                total_prices.append(total)

                # 배송 조건 확인 및 quote 호출
                if total >= 30000 and is_member:
                    quote(price, quantity, shipping=0)

                else:
                    quote(price, quantity)

                break

        else:
            print(product_name, "상품을 찾을 수 없습니다.")

    final_total = sum_values(*total_prices)
    print("누적 주문 금액:", final_total, "원")

    orders.append(final_total)
#-----------------------------------------------------------
# 3번 수량 일괄 정산 리포트
def report():

    quantities = [2,3,0,-1,1]

    prices = [price for item, price in items]

    amount_list = [
        price * n
        for price, n in zip(prices, quantities)
        if n > 0
    ]

    print("[수량별 정산 금액]")
    print(amount_list)

    settlement = {
        str(i + 1): amount
        for i, amount in enumerate(amount_list)
    }

    print("[정산 리포트]")
    print(settlement)

#-----------------------------------------------------------
# 4번 보유 vs 관심 상품 비교
def compare():
    owned_items = {"notebook", "pen"}
    wish_items = {"book", "pen"}
    
    print(sorted(owned_items & wish_items))
    print(sorted(owned_items - wish_items))
    print(sorted(owned_items | wish_items))


#-----------------------------------------------------------
# 5번 주문 내역 JSON 저장 및 불러오기
def load_json():

    #현재까지의 주문/사용자 요약 딕셔너리
    items1 = {"사용자": user_name, "총 주문액": sum(orders)}

    #json 문자열로 반환
    json_data = json.dumps(items1, ensure_ascii=False)

    print("[json 저장]")
    print(json_data)

    #json 문자열을 다시 딕셔너리로 변환
    result = json.loads(json_data)
    print("[json 불러오기]")
    print(result)

    # 총 주문액 확인
    print("복원된 총 주문액:", result["총 주문액"])

#-----------------------------------------------------------
# 6번 회원 프로필 및 추가 메모
def member(**kwargs):
    user_profile = profile(**kwargs)

    print("[회원 프로필]")
    print(user_profile)

point = (10,20)
x,y = point

print("매장 포인트")
print(x,y)


#-----------------------------------------------------------
# 4. 메인 메뉴
def main():

    while True:

        print("\n=== 파이썬 스마트 스토어 & 학습 매니저 ===")
        print("1. 상품 목록 보기 (가격 정렬)")
        print("2. 주문 담기 및 견적 계산")
        print("3. 수량 일괄 정산 리포트 (컴프리헨션)")
        print("4. 보유 vs 관심 상품 비교 (집합 연산)")
        print("5. 주문 내역 JSON 저장 및 불러오기")
        print("6. 회원 프로필 / 추가 메모 등록 (**kwargs)")
        print("0. 종료")

        choice = input("메뉴 선택: ")

        if choice == "1":
            products()

        elif choice == "2":
            order()

        elif choice == "3":
            report()

        elif choice == "4":
            compare()

        elif choice == "5":
            load_json()

        elif choice == "6":
            member(name="주호", level="basic", rating="Platinum")

        elif choice == "0":
            print("프로그램을 종료합니다.")
            break

        else:
            print("잘못된 번호입니다. 다시 입력하세요.")

#--------------------------------------------------------------
# 5. 프로그램 실행
if __name__ == "__main__":
    main()
