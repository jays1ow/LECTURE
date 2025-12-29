# 카운트 다운이 있는 로또 번호 추첨기

#

# print(sb(1, 45))


# import random

# numbers = ['1','2','3','4','5','6']

# print(random.sample(numbers, 6))

# random.shffle(numbers)
# print(numbers)

# import time

# print(time.time())

# for i in range(5):
#    time.sleep(1)
#    print(f'1초 기다린 후 {i}출력')
    
    
# 카운트 다운이 있는 로또 번호 추첨기

# 1. 5초 카운트다운
# 2. 1~25수 중, 6개 숫자 무작위 출력
# 3. 5개의 숫자는 오름차순 정렬 필요

import random
import time 


# 반복문으로 남은 초 세기

# 방법 1 : range를 이용한 카운트 다운
for i in range(5, 0, -1):
    print(f'{i}초 남았습니다.')
    time.sleep(1)
    
    
# 방법 2 : f-string의 표현방식
# for i in range(5):
#    print(f'{5-i}초 남았습니다.')
#    time.sleep(1)
 
# 랜덤 번호 추출
numbers = range(1,45) # 연속된 정수 목록
lotto = list(random.sample(numbers, 6))


print(lotto)
lotto.sort()