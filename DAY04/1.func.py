# 함수 (function)
# 코드 재사용을 위한 블랙박스적인 블럭
# 입력하면, 처리하고, 반환합니다.

# 사용자 정의 함수
# 내장 함수


# 내장 함수
numbers = [1,2,3,4,5,6]
print(len(numbers)) # 컨테이너의 길이를 반환하는 내장함수
print(sum(numbers)) # 컨테이너의 합계를 반환하는 내장함수
print(abs(-100)) # 주어진 수치형 값의 절댓값을 반환하는 내장함수


print('== 사용자 정의함수==')
# 1단계 : 선언 (define)
# 함수를 만들었기 때문
def abs_num(n): # 매개변수 n = -123
    if n > 1:
        answer = n
    else:
        answer = -1 * n
    return answer

# 2단계 : 호출(call)

i = -123 # -123은 인자 i
result = abs_num(i) # 함수 내에서 매개변수 (n = -123) 으로 작용
print(result)

# 똑같은 함수이다
def abs_num(n): 
    if n > 1:
        return = n
    else:
        return = -1 * n
    return answer

# return 이라는 키워드를 만나게 되면, 함수 종료

