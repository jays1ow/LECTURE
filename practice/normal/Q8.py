# [실습 8] 도서 인기 순위 정렬
# 다음은 도서관의 도서 대출 목록입니다. 도서들을 다음 기준에 따라 정렬하여 인기 순위를 매기려고 합니다.

# [정렬 기준]
# 1. 대출 횟수(loans)가 많은 순서대로 (내림차순)
# 2. 대출 횟수가 같다면, 출판 연도(year)가 최신인 순서대로 (내림차순)

books = [
    {'title': '파이썬 기초', 'loans': 45, 'year': 2021},
    {'title': '데이터 분석 실무', 'loans': 72, 'year': 2023},
    {'title': '머신러닝 입문', 'loans': 45, 'year': 2022},
    {'title': '딥러닝 가이드', 'loans': 72, 'year': 2021},
    {'title': '통계학의 이해', 'loans': 30, 'year': 2020}
]

# 로직 작성 (sorted() 또는 sort() 함수와 lambda를 활용하세요)

for book in sorted_books:
    print(f"{book['title']}(대출:{book['loans']}, 연도: {book['year']})")

    

# print(sorted_books)
