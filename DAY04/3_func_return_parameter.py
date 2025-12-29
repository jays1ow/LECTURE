# 반환값과 매개변수 유무 

#반환값 X, 매개변수 O
# 선언할 때는 실행 X
def hello(name):
    print('함수 안에서 출력') # 2-1
    print(f"안녕하세요!{name}님") # 2-2
    
print('함수 밖에서 출력') # 1
print(hello('jun')) # 2 
# 3 -> hello 함수가 반환하는 것이 없기 때문에 None 출력

# 매개변수와 반환값은 함수를 구성할 때 필수 요소는 아니다.
# 즉, 없어도 함수를 정의할 수 있다
# 원하는 설꼐에 따라 선택하여 사용하면 된다

def welcome():
    print("Welcome to Python world")
    
    
print()    
# 자연수 N을 입력받아, N줄까지 별을 출력하는 함수를 만드시오
# 첫번째 줄은 별이 1개이며, N번재 줄은 N개의 별이 찍혀야함

# ex) 만약 N이 3이라면?
# *
# **
# ***

N = int(input('정수를 입력해 주세요 : '))

# 함수 정의(define)
# 매개 변수 0, 반환값 X
def print_stars(n):
    for i in range(1, n+1):
    print('*' * i)

print_stars(N)

# 잘못된 케이스 1
# TypeError: print_stars() missing 1 required positional argument: 'n'
# 입력받아야 하는데, 입력받지 못함
# print_stars()

# 잘못된 케이스 2
# print(printstars(N))
# 파이썬에서 자체적으로 없다 -> None        
        
        
        
        
        
        
sales = [2000, 3000, 4000, 1000, 1500, 3800, 200, 2900, 1300]
(1) for문을 사용하여 아래 내용을 확인해 보세요.
최고 매출이 일어난 일차(1부터 시작)와 해당 금액
최저 매출이 일어난 일차와 해당 금액
(2) 새로운 매출 리스트가 들어 왔을 때, 위 코드를 다시 반복하지 않도록 함수를 만드려고 합니다.
sales_min_max 함수를 선언하고, new_sales에서의 상황을 확인해 보세요.
(출력, 반환 등의 제약조건이 주어져 있지 않습니다. 함수 설계를 보다 자유롭게 수행해 보세요)
new_sales = [400, 1000, 10, 100, 554, 340, 300, 2040, 1060]