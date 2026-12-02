# [1번] 포트폴리오 폴더 구조, 가상환경 및 환경변수 보안 설계
# 하나의 포트폴리오 저장소로 관리하기 위한 디렉터리 구조와 실행·보안 기준을 설계

#1-1
#beautifulsoup4,  python-dotenv,  llama-index-core,  pypdf,   streamlit 역할을 각각 설명
#beautifulsoup4 : HTML 문서를 분석하고 필요한 데이터를 추출
#python-dotenv : .env 파일에 저장된 환경변수 불러오기
#llama-index-core : 문서 데이터를 인덱싱 / 질의응답을 구현
#pypdf : PDF 파일을 읽고 텍스트 추출
#streamlit : 파이썬을 이용하여 웹 애플리케이션을 구현 (배포)

# [2번] 순수 계산·검증 코어 모듈(common.py) 구현
# 콘솔 프로젝트와 Streamlit 웹 앱 양쪽에서 재사용할 순수 함수 모듈 common.py를 구현

import csv
import io
import json

#2-1
#입력 문자열의 앞뒤 공백(strip())을 제거하고 정수 변환 및 허용 범위를 검사하며,
#잘못된 값("abc", "ㅗ", 범위 이탈 등)에 대해 한글 메시지가 담긴 ValueError를 발생시키는 검증 함수를 작성
def validate_int(raw):
    try:
        quantity = int(raw.strip())
    except ValueError:
        raise ValueError("정수를 입력하세요.")

    if not 1 <= quantity <= 100:
        raise ValueError("1~100 사이의 값을 입력하세요.")

    return quantity

#2-2
#quote(price, quantity, shipping=3000)와 sum_values(*args) 함수를 구현하고,
#print()만 하는 함수와 return으로 값을 반환하는 함수의 차이를 설명
def quote(price, quantity, shipping = 3000):
    return price * quantity + shipping

def sum_values(*args):
    return sum(args)

# print()는 값을 화면에 단순 출력, return은 함수의 실행 결과를 반환하여 저장 또는 재사용 가능

#2-3
#parse_sales(raw)와 summarize(rows)를 구현해
#CSV 바이트 검증(utf-8-sig, 크기 제한, 필수 열 ['product', 'quantity', 'price'], 행별 범위 검사)과
#집계(revenue, quantity, by_product)를 처리
MAX_BYTES = 2_000_000

def parse_sales(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("파일 크기가 너무 큽니다.")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc :
        raise ValueError("CSV는 UTF-8로 저장하세요.") from exc

    reader = csv.DictReader(io.StringIO(text))

    required = {"product", "price", "quantity"}

    if not required.issubset(reader.fieldnames):
        raise ValueError("필수 열 누락")

    rows = []

    for row in reader:
        name = (raw["product"] of "").strip()

def summarize(rows):
    by_product = {}
    for row in rows:
        name = row["product"]
        by_product[name] = by_product.get(name, 0) + row['quantity'] * row['price']
    return {'reveune':sum(by_product.values),
            'quantity': sum(row['quantity'] for row in rows),
            'by_product': by_product}

try:
    row.decode('utf-8-sig')
except UnicodeDecodeError as exc:
    raise ValueError('TXT는 UTF-8로 저장하세요.') from exc

# [3번] 자료구조·집합 연산·JSON·컴프리헨션 로직 구현
# 포트폴리오의 상품 정렬, 비교, 정산 리포트, 데이터 직렬화에 쓰일 핵심 자료구조 로직을 구현

#3-1
#상품 목록을 sorted(..., key=lambda item: item[1], reverse=True)로 정렬하고
#인덱싱/슬라이싱(items[0], items[-1], items[:3])으로 최고가·최저가·추천 TOP 3를 추출

products = {
    "콘칩" : 3000,
    "빼빼로" : 4000,
    "포카칩" : 5000,
    "쫀득쿠키칩": 6000
}

items = sorted(products.items(),
               key=lambda item: item[1],
               reverse=True)

print("최고가: ", items[0])
print("최저가: ", items[-1])
print("추천 TOP 3: ", items[3])

#3-2
#보유 상품 집합과 관심 상품 집합의 교집합(&), 차집합(-), 합집합(|)을 구해 sorted()로 정렬
#{} 대신 set()으로 빈 집합을 만들어야 하는 이유

owned = {"콘칩", "빼빼로", "쫀득쿠키칩"}
interested = {"빼빼로", "포카칩"}

print(sorted(owned & interested))
print(sorted(owned - interested))
print(sorted(owned | interested))

# {}는 빈 딕셔너리이므로 빈집합을 만들 때는 set()을 사용해야함

#3-3
#수량 목록에서 0 이하를 제외한 금액 리스트(리스트 컴프리헨션)와
#"1", "2" 키를 갖는 정산 리포트(딕셔너리 컴프리헨션)를 만들고
#son.dumps(..., ensure_ascii=False)와  json.loads()로 직렬화·복원을 검증

quantity = [1,2,0,-1,3]
amount = [q  * 8000 for q in quantity if q > 0]
report = {
    str(i + 1): amount[i]
    for i in range(len(amount))
}
data = json.dumps(report, ensure_ascii=False)
result = json.loads(data)

print(amount)
print(data)
print(result)
print(report == result)

# [4번] 콘솔 진입점 및 메뉴 루프(0~6번) 구현
# 포트폴리오의 터미널 실행 진입점을 구현해 project_guide.html의 메뉴 요구사항을 충족

#4-1
#시작 시 프로그램 이름, 수업 시간(60), sys.executable을 출력
import sys
print("Hello, Python!")
print("수업 시간: ", 60)
print("실행기: ", sys.executable)

#4-2
#while True:와 if / elif / else로 1~6번 메뉴와 0번(break 종료) 메뉴를 구성하고
#profile(**kwargs) 및 튜플 언패킹(x, y = (10, 20))을 반영
def profile(**kwargs):
    return kwargs
point = (10, 20)
x, y = point
print(x, y)
