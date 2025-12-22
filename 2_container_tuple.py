# 튜플

# 1. 순서가 존재하는 자료형
# 2. 불변 자료형

# 튜플 생성 (값, 값, 값)

numbers(10, 20, 30, 40, 50)
print(numbers)
print(type(numbers))

# 연산 가능(+, *)
numbers_1 = (1,2)
numbers_2 = (3,4)
numbers_3 = numbers_1 + numbers_2

print(numbers_1 + numbers_2)
print(type(numbers_1 + numbers_2))

print(numbers_3)
print(type(numbers_3)


# 특징 1 : 순서가 있는 자료형
# 인덱스로 각 값에 접근

print(numbers) 
print(numbers[1]) 
print(numbers[-1])

# 튜플[시작:끝:간격] 슬라이싱 가능
print(numbers[1:4:2])

# 특징 2 : 
# 변경 불가능

# 수정
numbers[1] = -1
# TypeError: 'tuple' object does not support item assignment

# 추가
numbers.appen

# 삭제
numbers.pop()

