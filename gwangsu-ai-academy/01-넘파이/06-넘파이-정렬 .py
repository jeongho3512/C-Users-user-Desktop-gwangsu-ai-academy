import numpy as np

# 넘파이 정렬

# arr = np.random.randint(10,size=10)
# print(arr)
# print(arr.sort())
# print(arr) #원본 값을 바꿔줌
# 원본을 바꿈=> arr.sort()

#원본의 영향을 주기 싫을때
# print(np.sort(arr))
# print(arr)

# 내침차순
# print(np.sort(arr)[::-1])
# arr2 = np.sort(arr)[::-1]
# print(arr2)



np.random.seed(42)
# 2차원 배열 정렬
arr = np.random.randint(15,size=(3,4))
# print(arr)

#행단위 정렬
print(np.sort(arr,axis=1)) 

#열단위
print(np.sort(arr,axis=0))



