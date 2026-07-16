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
data = xlrd.open_workbook("test/Outsever.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    modified_line = []
    for j, val in enumerate(line):
        if j in [1, 2] and isinstance(val, float):  # 第二列和第三列，并且是浮点数
            modified_line.append(round(val, 3))  # 四舍五入到两位小数
        else:
            modified_line.append(val)
    sever.append(modified_line)  # 将line加入到sever中，sever是二维list
#sever = np.array(sever)  # 从二维list变成数组


user = []

data = xlrd.open_workbook("test/Outuser.xls")  # 读取文件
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
users=[]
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
    users.append(modified_line)  # 将line加入到user中，user是二维list

bb=[]

aa = [[] for i in range(len(user))]
print(aa)
for i in range(len(user)):
    for j in range(len(sever)):
        if (user[i][1]-sever[j][1])*(user[i][1]-sever[j][1])+(user[i][2]-sever[j][2])*(user[i][2]-sever[j][2])<=4:
            aa[i].append(sever[j][0])

print(aa)

for i in range(len(aa)):
    if len(aa[i])!=0:
        bb.append(user[i][0])
print(bb)
print(len(bb))

cc=[]
for i in range(len(bb)):
    if i%2==0:
        cc.append(int(bb[i]))
print(len(cc))
print(cc)
sheets = {}
workbook = xlwt.Workbook()
sheets[0] = workbook.add_sheet('sheet{}'.format(0))
for i in range(len(cc)):
    for j in range(len(users[cc[i]-1])):
        sheets[0].write(i, j, users[cc[i]-1][j])

workbook.save("test/Outuser2.xls")
