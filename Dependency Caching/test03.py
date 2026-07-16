import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import random
import copy
import xlrd
import xlwt  #对xls文件进行改写
DAGG =  [[111.0, 85.0], [123.0, 85.0], [85.0, 1.0], [52.0, 1.0]]
DAG1 = []  # DAG图节点
DAG2 = []  # DAG图该节点对应前置节点数量
DAG3 = []  # DAG图前置节点集合
DAG4 = []  # DAG图后置节点集合
for j in range(len(DAGG)):
    if DAGG[j][0] not in DAG1:
        DAG1.append(DAGG[j][0])
        DAG2.append(0)
        DAG3.append([])
        DAG4.append(DAGG[j][1])
    if DAGG[j][0] in DAG1:
        DAG4[DAG1.index(DAGG[j][0])] = DAGG[j][1]
    if DAGG[j][1] not in DAG1:
        DAG1.append(DAGG[j][1])
        DAG2.append(1)
        DAG3.append([DAGG[j][0]])
        DAG4.append(-1)
        continue
    if DAGG[j][1] in DAG1:
        DAG2[DAG1.index(DAGG[j][1])] = DAG2[DAG1.index(DAGG[j][1])] + 1
        DAG3[DAG1.index(DAGG[j][1])].append(DAGG[j][0])

for ii in range(1,5):
    print(ii)
DAG1.remove(85)
print(DAG1)
print(DAG2)
print(DAG3)
print(DAG4)
print(random.randint(2,2))
