import pandas as pd
import numpy as np

# 딕셔너리로 생성시 자동으로 키가 시리즈의 인덱스로 들어감
series =pd.Series({'사과':1200,'딸기':3500,'키위':2100})
#print(series)

# 단일값 접금
# print(series['사과'])
# print(series['딸기'])


# #결과 값이 시리즈 타입(객체)로 리턴됨
# print(series[['딸기','사과']])

#과일중에 2000원 이상 과일을 시리즈로 뽑아내기
#조건 필터링을 통한 접근(불린 인덱싱) => 시리즈도 넘파이 처럼 불린인덱싱이 지원됨
# print( series[series >= 2000]) #시리즈로 뽑아줌



#행번호 인덱싱
# print(series[1:3])
#print(series[0,3]) # 단일값
# print(series[:])

# 인덱스기반 인덱싱
# print(series['사과':'키위'])
# print(series['사과':'딸기'])




# iloc 함수활용 i = integer
# print(series.iloc[0:3]) #iloc는 함수로 표현함
# print(series.iloc[1:3])

#특정 위치에 있는 값 가져오기
# print(series.iloc[0])


# 시리즈 추가
# 없으면 추가 ,있으면 업데이트
# 인덱스 이름으로 
# series.loc['바나나'] = 5000
# print(series)

 # series.loc['참외'] = 6000
 # print(series)

# # 업데이트
# series['참외'] = 7000
# print(series)

# series.iloc[-1] = 9000


 # 삭제
 # series.drop('사과',inplace=True) 
 # print(series)


 # series_2 = series.drop('사과') 
 # print(series_2)



# series.drop(['딸기','바나나'],inplace=True) 
# print(series)



