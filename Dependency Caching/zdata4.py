import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import math
import BFS
import random
import copy
import xlwt
import datetime
starttime = datetime.datetime.now()

#sever[0]是序列  [1]是坐标x    [2]是坐标y     [4]是服务器大小
#sevf是该序列 服务器搭载的文件
#state表示该序列文件的状态，为0就是已搭载，不为0就是剩余延迟
#file[0]是文件序列  [1]是文件大小   [2]是该文件获取延迟
sever = []  # 先声明一个空list
sevf = []
state = []
data = xlrd.open_workbook("test/request.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
rr = table.col_values(0)  # 读取每第一列数据
rt = list(map(int,rr))

print(rt)

user = []
data = xlrd.open_workbook("test/Users.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    modified_line = []
    for j, val in enumerate(line):
        if j in [1, 2] and isinstance(val, float):  # 第二列和第三列，并且是浮点数
            modified_line.append(round(val, 2))  # 四舍五入到两位小数
        else:
            modified_line.append(val)
    user.append(modified_line)  # 将line加入到user中，user是二维list
#user = np.array(user)  # 从二维list变成数组


sheets={}
T=1
workbook = xlwt.Workbook()

sheets[0] = workbook.add_sheet('sheet{}'.format(0))
for i in range(len(user)):
    for j in range(3):
        sheets[0].write(i, j, user[i][j])
while T<=70:
    for i in range(len(user)):
        sheets[0].write(i, T+2, rt[0])
        rt.pop(0)
    T=T+1
workbook.save("test/User2.xls")
