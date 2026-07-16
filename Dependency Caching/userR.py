import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import math
import BFS
import random
import copy
import xlwt
sheets = {}
#对初始记事本用户请求进行数据清洗

data = xlrd.open_workbook("test/yuan.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
a = table.col_values(0)  # 读取每列数据
b = table.col_values(1)  # 读取每列数据
c = table.col_values(2)  # 读取每列数据
# 保留两位小数
b = [round(x, 2) if isinstance(x, (int, float)) else x for x in b]
c = [round(x, 2) if isinstance(x, (int, float)) else x for x in c]
table = data.sheet_by_index(1)  # 按索引获取工作表，0就是工作表1
d = table.col_values(0)  # 读取每列数据

workbook = xlwt.Workbook()
count = 1
while len(d) >= len(a):
    sheets[count] = workbook.add_sheet('Sheet{}'.format(count))
    for i in range(len(a)):
        sheets[count].write(i, 0, a[i])
        sheets[count].write(i, 1, b[i])
        sheets[count].write(i, 2, c[i])
        sheets[count].write(i, 3, d[0])
        d.pop(0)
    count = count + 1

if len(d) != 0:
    sheets[count] = workbook.add_sheet('Sheet{}'.format(count))
    for i in range(len(d)):
        sheets[count].write(i, 0, a[i])
        sheets[count].write(i, 1, b[i])
        sheets[count].write(i, 2, c[i])
        sheets[count].write(i, 3, d[0])
        d.pop(0)
workbook.save("test/Users.xls")
print("complete")
