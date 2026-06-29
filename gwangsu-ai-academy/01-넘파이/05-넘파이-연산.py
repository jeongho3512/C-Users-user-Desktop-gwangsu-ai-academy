import numpy as np

# 넘파이 연산
# 행렬 연산을 기반으로함

arr1 = np.array([
                    [1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]
                ])

arr2 = np.array([
                    [2, 2, 2],
                    [2, 2, 2],
                    [2, 2, 2]]
                )

# print(arr1+arr2)
# print(arr1.__add__(arr2))
# print(np.add(arr1,arr2))
# print(np.subtract(arr1,arr2))
# print(np.multiply(arr1,arr2))
# print(arr1 @ arr2)

#원소 곱(element-wise): 위치가 같은 값끼리 곱한다
#기본적인 데이터 분석에는 (*) 하니ㅏ씩 대응


#@ =>행렬 곱 (matrix multiplication)
#수학에서의 행렬곱
# 변환,계산,예측(머신러닝,딥러닝) = 선형대수
# 가중치 = 재료들을 섞어서 새로운 값 생성

# print(arr1 * arr2)
# print(np.multiply(arr1,arr2))

# print(arr1 @ arr2)
# print(np.matmul(arr1,arr2))

#스칼라(상수)와의 곱
# print(3 * arr1) # 브로드 캐스팅
# print(3 + arr1) # 

# a =[1,2]
# print(a * 3)
# print(np.array(a) * 3)


# 몫과 나머지
print( arr2 // 2) # //:몫
print(arr2 % 2)  # %: 나머지
