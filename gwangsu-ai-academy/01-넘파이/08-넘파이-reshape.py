import numpy as np

arr = np.arange(12)
#print(arr) # 원본은 바꾸지 않음

# arr.reshape(3,4)
# print(arr.reshape(3,4))

# #이 차원은 알아서 계산해줘 <=
# print(arr.reshape(-1,4))
# print(arr.reshape(2,-1))




arr = np.array([
                    [1, 2, 3], 
                    [0, 1, 4]
               ])

print(arr.flatten()) # 1차원 배열로 만드는 함수