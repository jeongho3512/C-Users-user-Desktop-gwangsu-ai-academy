import pandas as pd
import numpy as np

# 2차원 데이타 구조
# excel 문서의 시트와 유사, RDBMS 테이블과 유사
# 행 과 열로 구성
# 각 열별로 데이타 타입을 가짐
# 시리즈 + 컬럼

# df = pd.DataFrame([
#     [1,2,3],
#     [4,5,6],
#     [7,8,9],
# ])
# print(df)


# df = pd.DataFrame(np.array([
#     [1,2,3],
#     [4,5,6],
#     [7,8,9],
# ])), columns = ['가','나','다'], index =['a','b','c']
# print(df)


#딕셔너리를 통한 생성
data = {
    '이름': ['김철수', '이영희', '홍길동'], 
    '학교': ['서울고', '대전고', '경기고'], 
    '점수': [80, 95, 85]
}
df =pd.DataFrame(data=data)
print(df.T)



#데이터 프레임 속성확인
# print(df.index)
# print(df.columns)
#  print(values)

# print(df.shape)
# print(df,ndim)
# print(size) # 요소의 갯수 확인
# print(df.dtype) # 데이터 타입 확인


#인덱스 수정(단독 수정 불가)
# df.index = ['1번','2번',3번']
# print(df)
# print(df.index)