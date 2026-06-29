import numpy as np

# arr =  np.array([10, 20, 30, 40, 50])
# print(arr)

# 30보다 큰 값만 뽑아 내시오.
# for value in arr:
# if value > 30:
# print(value)
# 그런데 넘파이 배열 에서는 for문을 돌리면 왕따 당함
# for 문 안돌리려고 numpy 배열 쓰는것

# condition = arr > 30
# print(condition) #[False False False Ture Ture ]
# #result = arr [condition]
# result = arr[[False ,False, False ,True ,True]] 
# print(result)

# print(arr[arr >30])



# 조건 : 짝수만 선택
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# print(arr [arr % 2 == 0 ])

#1부터 1000까지의 배열을 만들고 그중에서 7의 배수이자 11의 배수인 숫자들만 뽑아내시오.
#[ 77 154 231 308 385 462 539 616 693 770 847 924]
# numpy 배열 연산에서는 |&(파이프 기호)
# 파이선 기본 문법은 and or
# arr = np.arange(1,1001)

# print(arr[(arr % 7 == 0) & (arr % 11 ==0)  ])

# # 1부터 1000까지의 배열을 만을고 그중에서 7의 배수거나 11의배수인 숫자들만 뽑아내기
# print(arr[(arr % 7 == 0) | (arr % 11 ==0)  ])

# #1부터 1000까지의 배열에서 짝수이면서 100의 배수 
# #[100 200 300 400 500 600 700 800 900 1000]
# print(arr[(arr % 2 == 0) & (arr % 100 ==0)  ])



#팬시 인덱싱
# import numpy as np

# arr = np.array([10,20,30,40,50])

# print(arr[2])

# print(arr[[0,2,4]])
# print(arr[[1,1,1]])
# print(arr[[4,1,4]])

#fancy indexing
# (펜시 인덱싱)은 인덱스로 리스트나 배열을 전달해서 원하는 위치의 값들을 한번의 선택하는 방식

#일반인덱싱:하나 선택
#슬라이싱:연속 선택
#펜시 인덱싱:원하는 위치 여러개 선택







# 불린 인덱싱과 팬시 인덱싱의 차이
# 불린 인덱싱: arr > 30  조건선택
# 펜시 인덱싱:arr[[0,2]] 위치선택


import numpy as np

scores = np.array([
 [80,90,100],
 [70,60,80],
 [95,85,90]
])

scores[[0,2]]
print(scores[ :, [0,2]])