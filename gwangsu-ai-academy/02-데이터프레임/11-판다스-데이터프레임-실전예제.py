import pandas as pd
import numpy as np

df_emp = pd.read_csv('./emp.csv')

# df_emp.info()
# print(df_emp.describe())
# print(df_emp.head())


# 사원이름과 월급을 출력
# print(df_emp[['ename','sal']])
# print(df_emp.loc[: , ['ename','sal']])


# 사원번호(empno),이름(ename),월급(sal), 직업(job)을 출력
# print(df_emp[["empno",'ename','sal','job']])



# 월급이 3000이상인 사원들의 이름과 월급을 출력

#print(df_emp[['ename','sal']][df_emp['sal']>=3000])




