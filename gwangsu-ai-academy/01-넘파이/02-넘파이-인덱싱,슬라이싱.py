import numpy as np

#인덱싱
# 넘파이 배열을 읽는 방법은 리스트의 인덱싱과 같음
# arr = np.array([0,1,2,3,4])
# print(arr[2])
# print(arr[-2])
# print(arr.dtype)

# arr =  np.array([
#                     [0, 1, 2], 
#                     [3, 4, 5]
#                 ])

# # 해당 배열의 차원을 출력 (2,3)
# # 0을 뽑아 내기
# # 5를 뽑아내기

# print(arr.shape)
# print(arr[0][0])
# print(arr[-1][-1])


# 넘파이는 좌표 방식 접근도 지원



#슬라이싱
# arr = np.array([10, 20, 30, 40, 50, 60, 70])
# print("원본 배열:", arr)

# # 인덱스 4부터 끝까지
# print(arr[4:])

# #인덱스 1부터 3까지 (1부터 4사이)
# print(arr[1:4])

# #처음부터 끝까지,2칸씩 건너뛰기
# print(arr[::2])

#2차원 배열 슬라이싱
arr = np.array([
                    [0, 1, 2, 3], 
                    [4, 5, 6, 7]
                ])
print(arr.shape)

#첫번쨰 행 전체
# print(arr[0,:])
# print(arr[0][:])
# #두번째 행 전체 [4 5 6 7]
# print(arr[1][:])
# print(arr[1,:])

# #두번째 열 전체[1 5]
# print(arr[0,1])
# print(arr[1,1])
# print(arr[:,1])

#두번쨰 행의 두번쨰 열부터 끝열까지 [5 6 7]
print(arr[1,1:])


