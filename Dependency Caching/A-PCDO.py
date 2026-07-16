from copy import deepcopy

import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import math
import BFS
import random
import copy
import xlwt
import datetime
import DAGDO
starttime = datetime.datetime.now()


#sever[0]是序列  [1]是坐标x    [2]是坐标y     [4]是服务器大小
#sevf是该序列 服务器搭载的文件
#state表示该序列文件的状态，为0就是已搭载，不为0就是剩余延迟
#file[0]是文件序列  [1]是文件大小   [2]是该文件获取延迟
sever = []  # 先声明一个空list
sevf = []
state = []
data = xlrd.open_workbook("test/Severs.xls")  # 读取文件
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

table = data.sheet_by_index(1)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    sevf.append(line)  # 将line加入到sevf中，sevf是二维list
#sevf = np.array(sevf)  # 从二维list变成数组

table = data.sheet_by_index(2)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    state.append(line)  # 将line加入到state中，state是二维list
#state = np.array(state)  # 从二维list变成数组
zjstate = [[0]*len(state[0]) for i in range(len(state))]    # 中继剩余时间

#获取文件信息，0表示序列  1表示大小
file = []
data = xlrd.open_workbook("test/file.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    file.append(line)  # 将line加入到file中，file是二维list
#file = np.array(file)  # 从二维list变成数组

#获取DAG图集合
DAG = []
data = xlrd.open_workbook("test/DAG.xls")  # 读取文件
for i in range(200):
    da = []
    table = data.sheet_by_index(i)  # 按索引获取工作表，0就是工作表1
    for j in range(table.nrows):  # table.nrows表示总行数
        line = table.row_values(j)  # 读取每行数据，保存在line里面，line是list
        da.append(line)  # 将line加入到file中，file是二维list
    DAG.append(da)
    #file = np.array(file)  # 从二维list变成数组

#获取某时刻下哪些用户发出请求
usnum = []
data = xlrd.open_workbook("test/usernum.xls")  # 读取随机数
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    usnum.append(line)  # 将line加入到file中，file是二维list
#file = np.array(file)  # 从二维list变成数组

clannd = 3   #每台服务器通道数
cpuu = 100   #cpu计算总速率
clan = [[0]*clannd for i in range(len(sever))]  #记录排队的最早完成时间

#计算每个子任务的处理时间大小固定，与其本身数据量有关
for i in range(len(file)):
    a = math.ceil(file[i][2]*clannd/cpuu)
    # a = a/10
    file[i].append(a)

#用户请求信息获取
user = []  # 先声明一个空list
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
#获取每个文件获取延迟，根据ZF.py计算
# maxz = 0
# data = xlrd.open_workbook("test/ZF.xls")  # 读取文件
# table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
# zff = table.col_values(1)  # 读取每第一列数据
# zf = list(map(int,zff))
# #print(zf)
# for i in range(len(zf)):
#     if maxz <= zf[i]:
#         maxz = zf[i]
# #print(maxz)
# ZF0 = (maxz+1)*maxz/2

T = 0  #设初始时隙
R = 2  #设置服务器覆盖半径
e = 1  #设置中继单位跳数延迟
zcl = 7
zf = zcl  #设置获取延迟
cloud = zcl  #设置到云的绕过延迟
r = 0.9 #权值计算参数
Alldelay = 0 #计算总延迟
Hit = 0  #计算命中率
DelayHit = 0  #计算延迟命中率
Avedelay = 0   #计算平均延迟
slot = 1  #时隙间隔
sheets = {}    #创建的工作表数量

UU = 5   #变量设置，每个时隙发送请求的用户数量
DA = 5   #变量设置，子任务数量
UD = UU*DA
# TTT1=0
# TTT2=0
# TTT3=0

#遍历所有用户，计算在其范围内的服务器
around = []
for m in range(len(user)):
    a = []
    for j in range(len(sever)):
        d = math.sqrt(math.pow((user[m][1] - sever[j][1]), 2) + math.pow((user[m][2] - sever[j][2]), 2))
        if d <= R:
            a.append(j+1)
    around.append(a)
# around = np.array(around)  # 从二维list变成数组

#初始化权值
fsweight = [[-1]*len(file) for i in range(len(sever))]
#设置每个文件在每个服务器中的权值初始值，即Aggdelay和cumudelay
fscumdelay = [[-1]*len(file) for i in range(len(sever))]
for i in range(len(sever)):
    for j in range(len(file)):
        fscumdelay[i][j] = 0
        if j+1 in sevf[i]:
            fsweight[i][j] = zf
        else:
            fsweight[i][j] = 0
#fscumdelay = np.array(fscumdelay)
#fsweight = np.array(fsweight)
#print(fsweight)


#数组中查找指定元素下标函数
def findx(A,a):
    for i in range(len(A)):
        if a == A[i]:
            return i



#计算每个服务器中当前时刻正在获取的文件数量
sfetchingnum = [0]*len(sever)
def upfetchnum():
    for i in range(len(sfetchingnum)):
        sfetchingnum[i] = 0
    for i in range(len(sever)):
        for j in range(len(state[i])):
            if state[i][j] != 0:
                sfetchingnum[i] = sfetchingnum[i] + 1

#计算服务器当前所缓存文件总大小
def sizef(s):
    su = 0
    for i in range(len(s)):
        su = su + file[int(s[i]-1)][1]
    return su


def arou(mmm,sss):
    xx = e*BFS.BFS(around[mmm-1][0]-1,sss-1)
    for i in range(len(around[mmm-1])):
        if e*BFS.BFS(around[mmm-1][i]-1,sss-1) < xx:
            xx = e*BFS.BFS(around[mmm-1][i]-1,sss-1)
    return xx

def weightkn(T,node):
    sn = []
    cacul = 0
    kn = 0
    for i in range(len(sevf)):
        if node in sevf[i]:
            sn.append(i)
    if len(sn)!=0:
        for j in range(len(sn)):
            k = sn[j]
            cacul = cacul + max(state[k][sevf[k].index(node)],zjstate[k][sevf[k].index(node)],min(clan[k])-T)+ file[int(node - 1)][3]

        kn = round(cacul / len(sn), 2)

    return kn

def weightwn(node,node2):
    sn = []
    sn2 = []
    wcont = 0
    wn = 0
    for i in range(len(sevf)):
        if node in sevf[i]:
            sn.append(i)
        if node2 in sevf[i]:
            sn2.append(i)
    if len(sn)!=0:
        for j in range(len(sn)):
            k = sn[j]
            if len(sn2) != 0:
                for m in range(len(sn2)):
                    k2 = sn2[m]
                    wcont = wcont + e*BFS.BFS(k,k2)


    if len(sn)!=0 and len(sn2) != 0:
        wn = round(wcont/(len(sn)*len(sn2)),2)

    return wn


workbook = xlwt.Workbook()
#时隙循环开始
while T < 70:

    upfetchnum()
    # out = [[[-1]*5 for i in range(DA)] for i in range(UU)]
    # 三维数组，第一位表示用户数量，第二位表示子任务数量，#
    # 第三位0表示用户id   1表示子任务id   2表示处理任务的目标服务器   3表示计算完成时间   4表示标志位
    # 标志位 1表示本地处理    2表示本地延迟命中    3表示中继     4表示中继延迟命中     5表示获取      6表示绕过

    out=[]
    #存放结果的二维数组0表示用户id   1表示子任务id   2表示处理任务的目标服务器   3表示计算完成时间   4表示标志位
    critll = []  #存放关键路径的二维列表

    for i in range(UU):
        user_id = int(usnum[T][i])
        v_id = int(user[user_id-1][T+3])
        DAGG = DAG[v_id-1]
        DAG1 = []   #DAG图节点
        DAG2 = []   #DAG图该节点对应前置节点数量
        DAG3 = []   #DAG图前置节点集合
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

        DAGT = [-1]*len(DAG1)   #存储计算结束时间
        DAGS = [-1]*len(DAG1)   #存储处理服务器
        Flag = [-1] * len(DAG1)  # 存储标志位
        crit = []       #存储关键路径
        DAGsort = DAGDO.tpsort(DAGG)   #拓扑排序顺序

        DAGkn = [0] * len(DAG1)  # 平均计算时间
        DAGwn = [0] * len(DAG1)  # 平均传输时间
        DAGpred = [0] * len(DAG1)  # 上行权值
        DAGsucc = [0] * len(DAG1)  # 下行权值
        DAGweight = [0] * len(DAG1)  # 存储每个节点权值
        DAG2a = copy.deepcopy(DAG2)

        for j in range(len(DAG1)):
            DAGkn[j] = weightkn(T,DAG1[j])
        for j in range(len(DAGsort)):
            m = DAG1.index(DAGsort[j])
            n = DAG1.index(DAGsort[len(DAGsort)-1-j])

            if DAG4[n] == -1:
                DAGsucc[n] = DAGkn[n]
            if DAG4[n] != -1:
                DAGsucc[n] = DAGkn[n] + weightwn(DAG1[n],DAG4[n]) +DAGsucc[DAG1.index(DAG4[n])]

            if len(DAG3[m]) != 0:
                for jj in range(len(DAG3[m])):
                    jjj = DAG1.index(DAG3[m][jj])
                    xx = DAGkn[jjj] + weightwn(DAG1[m],DAG1[jjj]) + DAGpred[jjj]
                    if DAGpred[m] <= xx:
                        DAGpred[m] = xx

        for j in range(len(DAG1)):
            DAGweight[j] = DAGsucc[j] + DAGpred[j]

        ncp,pque=DAGDO.cirt(DAGG,DAG1,DAGweight)
        for jj in range(len(ncp)-1):
            crit.append([ncp[jj],ncp[jj]+1])

        for ci in range(len(ncp)):
            k = DAG1.index(ncp[ci])
            vv = DAG1[k]
            kw = 0
            minflag = -1
            if DAG2[k] == 0:
                for ii in range(len(sevf)):
                    if DAG1[k] in sevf[ii]:
                        ar = arou(user_id,ii+1)
                        st = state[ii][sevf[ii].index(DAG1[k])]
                        tt = max(T+ar, T+max(st,zjstate[ii][sevf[ii].index(DAG1[k])]), min(clan[ii])) + file[int(vv-1)][3]
                        if kw < tt:
                            kw = tt
                            minflag = ii+1
                            if ar == 0 and st == 0:
                                Flag[k] = 1
                            if ar == 0 and st != 0:
                                Flag[k] = 2
                            if ar != 0 and st == 0:
                                Flag[k] = 3
                            if ar != 0 and st != 0:
                                Flag[k] = 4

                if minflag == -1:
                    Flag[k] = random.randint(6, 6)
                    minflag = around[user_id-1][0]
                    if Flag[k] == 6:
                        kw =  2 * cloud
                    if Flag[k] == 5:
                        minzj = [0]
                        while True:
                            if sizef(sevf[minflag - 1]) + file[int(vv - 1)][1] > sever[0][3]:
                                devcid = random.randint(1, len(sevf[minflag - 1]))
                                minzj.append(max(state[minflag - 1][devcid - 1], zjstate[minflag - 1][devcid - 1]))
                                sevf[minflag - 1].pop(devcid - 1)
                                state[minflag - 1].pop(devcid - 1)
                                zjstate[minflag - 1].pop(devcid - 1)
                                continue

                            if sizef(sevf[minflag - 1]) + file[int(vv - 1)][1] <= sever[0][3]:
                                sevf[minflag - 1].append(vv)
                                state[minflag - 1].append(max(minzj) + zf)

                                kw = max(T + max(minzj) + zf, min(clan[minflag - 1])) + file[int(vv-1)][3]
                                zjstate[minflag - 1].append(kw - T)

                                break


            if DAG2[k] != 0:
                for ii in range(len(sevf)):
                    if DAG1[k] in sevf[ii]:
                        nn = DAG1.index(ncp[ci-1])
                        st = state[ii][sevf[ii].index(DAG1[k])]
                        tt = max(DAGT[nn]+e*BFS.BFS(ii,DAGS[nn]-1), T+max(st,zjstate[ii][sevf[ii].index(DAG1[k])]), min(clan[ii])) + file[int(vv-1)][3]
                        if kw < tt:
                            kw = tt
                            minflag = ii+1
                            if ii == DAGS[nn]-1 and st == 0:
                                Flag[k] = 1
                            if ii == DAGS[nn]-1 and st != 0:
                                Flag[k] = 2
                            if ii != DAGS[nn]-1 and st == 0:
                                Flag[k] = 3
                            if ii != DAGS[nn]-1 and st != 0:
                                Flag[k] = 4

                if minflag == -1:
                    Flag[k] = random.randint(6, 6)
                    minflag = DAGS[DAG1.index(ncp[ci-1])]
                    if Flag[k] == 6:
                        kw =  DAGT[DAG1.index(ncp[ci-1])]+2 * cloud
                    if Flag[k] == 5:
                        minzj = [0]
                        while True:
                            if sizef(sevf[minflag - 1]) + file[int(vv - 1)][1] > sever[0][3]:
                                devcid = random.randint(1, len(sevf[minflag - 1]))
                                minzj.append(max(state[minflag - 1][devcid - 1], zjstate[minflag - 1][devcid - 1]))
                                sevf[minflag - 1].pop(devcid - 1)
                                state[minflag - 1].pop(devcid - 1)
                                zjstate[minflag - 1].pop(devcid - 1)
                                continue

                            if sizef(sevf[minflag - 1]) + file[int(vv - 1)][1] <= sever[0][3]:
                                sevf[minflag - 1].append(vv)
                                state[minflag - 1].append(max(minzj) + zf)

                                kw = max(T + max(minzj) + zf, min(clan[minflag - 1])) + file[int(vv-1)][3]
                                zjstate[minflag - 1].append(kw - T)

                                break


            clan[minflag - 1][clan[minflag - 1].index(min(clan[minflag - 1]))] = kw
            DAGS[k] = minflag
            DAGT[k] = kw


        for pq in range(len(pque)):
            k = DAG1.index(pque[pq])
            vv = DAG1[k]
            kw = 0
            minflag = -1
            if DAG2[k] == 0:
                for ii in range(len(sevf)):
                    if DAG1[k] in sevf[ii]:
                        ar = arou(user_id, ii + 1)
                        st = state[ii][sevf[ii].index(DAG1[k])]
                        tt = max(T + ar, T + max(st, zjstate[ii][sevf[ii].index(DAG1[k])]), min(clan[ii])) + file[int(vv - 1)][3]
                        if kw < tt:
                            kw = tt
                            minflag = ii + 1
                            if ar == 0 and st == 0:
                                Flag[k] = 1
                            if ar == 0 and st != 0:
                                Flag[k] = 2
                            if ar != 0 and st == 0:
                                Flag[k] = 3
                            if ar != 0 and st != 0:
                                Flag[k] = 4

                if minflag == -1:
                    Flag[k] = random.randint(6, 6)
                    minflag = around[user_id - 1][0]
                    if Flag[k] == 6:
                        kw = 2 * cloud
                    if Flag[k] == 5:
                        minzj = [0]
                        while True:
                            if sizef(sevf[minflag - 1]) + file[int(vv - 1)][1] > sever[0][3]:
                                devcid = random.randint(1, len(sevf[minflag - 1]))
                                minzj.append(max(state[minflag - 1][devcid - 1], zjstate[minflag - 1][devcid - 1]))
                                sevf[minflag - 1].pop(devcid - 1)
                                state[minflag - 1].pop(devcid - 1)
                                zjstate[minflag - 1].pop(devcid - 1)
                                continue

                            if sizef(sevf[minflag - 1]) + file[int(vv - 1)][1] <= sever[0][3]:
                                sevf[minflag - 1].append(vv)
                                state[minflag - 1].append(max(minzj) + zf)

                                kw = max(T + max(minzj) + zf, min(clan[minflag - 1])) + file[int(vv - 1)][3]
                                zjstate[minflag - 1].append(kw - T)

                                break

            if DAG2[k] != 0:
                for iii in range(len(DAG3[k])):
                    for ii in range(len(sevf)):
                        if DAG1[k] in sevf[ii]:
                            nn = DAG1.index(DAG3[k][iii])
                            st = state[ii][sevf[ii].index(DAG1[k])]
                            tt = max(DAGT[nn] + e * BFS.BFS(ii, DAGS[nn] - 1),
                                     T + max(st, zjstate[ii][sevf[ii].index(DAG1[k])]), min(clan[ii])) + file[int(vv - 1)][3]
                            if kw < tt:
                                kw = tt
                                minflag = ii + 1
                                if ii == DAGS[nn] - 1 and st == 0:
                                    Flag[k] = 1
                                if ii == DAGS[nn] - 1 and st != 0:
                                    Flag[k] = 2
                                if ii != DAGS[nn] - 1 and st == 0:
                                    Flag[k] = 3
                                if ii != DAGS[nn] - 1 and st != 0:
                                    Flag[k] = 4

                if minflag == -1:
                    Flag[k] = random.randint(6, 6)
                    minflag = DAGS[DAG1.index(DAG3[k][0])]
                    if Flag[k] == 6:
                        kw = DAGT[DAG1.index(DAG3[k][0])] + 2 * cloud
                    if Flag[k] == 5:
                        minzj = [0]
                        while True:
                            if sizef(sevf[minflag - 1]) + file[int(vv - 1)][1] > sever[0][3]:
                                devcid = random.randint(1, len(sevf[minflag - 1]))
                                minzj.append(max(state[minflag - 1][devcid - 1], zjstate[minflag - 1][devcid - 1]))
                                sevf[minflag - 1].pop(devcid - 1)
                                state[minflag - 1].pop(devcid - 1)
                                zjstate[minflag - 1].pop(devcid - 1)
                                continue

                            if sizef(sevf[minflag - 1]) + file[int(vv - 1)][1] <= sever[0][3]:
                                sevf[minflag - 1].append(vv)
                                state[minflag - 1].append(max(minzj) + zf)

                                kw = max(T + max(minzj) + zf, min(clan[minflag - 1])) + file[int(vv - 1)][3]
                                zjstate[minflag - 1].append(kw - T)

                                break

            clan[minflag - 1][clan[minflag - 1].index(min(clan[minflag - 1]))] = kw
            DAGS[k] = minflag
            DAGT[k] = kw

            # if len(DAG3[k])!=0:
            #     cha = 0
            #     # 计算所有前置节点计算结束延迟加上到当前服务器的中继延迟是否比已经做出的策略中的开始计算延迟长，如果是则整个关键路径时间后延
            #     for p in range(len(DAG3[k])):
            #         # if DAGT[DAG1.index(DAG3[k][p])] != -1:
            #         if DAGT[DAG1.index(DAG3[k][p])] + e * BFS.BFS(DAGS[k] - 1, DAGS[DAG1.index(DAG3[k][p])] - 1) > DAGT[k] - \
            #                 file[int(DAG1[k] - 1)][3]:  # + e*BFS.BFS(DAGS[k]-1,ssq-1):
            #             cha = DAGT[DAG1.index(DAG3[k][p])] + e * BFS.BFS(DAGS[k] - 1, DAGS[DAG1.index(DAG3[k][p])] - 1) - \
            #                   DAGT[k] + file[int(DAG1[k] - 1)][3]  # - e*BFS.BFS(DAGS[k]-1,ssq-1)
            #             DAGT[k] = DAGT[k] + cha
            #             clan[DAGS[k] - 1][clan[DAGS[k] - 1].index(DAGT[k] - cha)] = DAGT[k]
            #             zjstate[DAGS[k] - 1][sevf[DAGS[k] - 1].index(DAG1[k])] = zjstate[DAGS[k] - 1][sevf[DAGS[k] - 1].index(DAG1[k])] + cha
            #
            # for q in range(1,len(ncp)):
            #     cha2 = 0
            #     k3 = DAG1.index(ncp[q])
            #     DAGshort = copy.deepcopy(DAG3[k3])
            #     for qq in range(len(DAGshort)):
            #         if DAGT[DAG1.index(DAGshort[qq])] != -1:
            #             if DAGT[DAG1.index(DAGshort[qq])] + e*BFS.BFS(DAGS[k3]-1,DAGS[DAG1.index(DAGshort[qq])]) > DAGT[k3] -  file[int(DAG1[k3] - 1)][3]:
            #                 cha2 = DAGT[DAG1.index(DAGshort[qq])] + e*BFS.BFS(DAGS[k3]-1,DAGS[DAG1.index(DAGshort[qq])]) - DAGT[k3] + file[int(DAG1[k3] - 1)][3]
            #                 DAGT[k3] = DAGT[k3] + cha2
            #                 clan[DAGS[k3] - 1][clan[DAGS[k3] - 1].index(DAGT[k3] - cha2)] = DAGT[k3]
            #                 zjstate[DAGS[k3] - 1][sevf[DAGS[k3] - 1].index(DAG1[k3])] = zjstate[DAGS[k3] - 1][sevf[DAGS[k3] - 1].index(DAG1[k3])] + cha2
            #
            #     for jjj in range(len(crit)):
            #         if crit[jjj][1] == DAG1[k]:
            #             crit[jjj][0] = DAG3[k][p]



        while True:
            Lis = []
            for m in range(len(DAG1)):
                if DAG2[m] == 0:
                    Lis.append(m)
            for n in range(len(Lis)):
                k = Lis[n]
                if len(DAG3[k]) == 0:
                    out.append([user_id, DAG1[k], DAGS[k], DAGT[k], Flag[k]])
                if len(DAG3[k]) != 0:
                    cha = 0
                    #计算所有前置节点计算结束延迟加上到当前服务器的中继延迟是否比已经做出的策略中的开始计算延迟长，如果是则整个关键路径时间后延
                    for p in range(len(DAG3[k])):
                        if Flag[k] != 6:
                            if DAGT[DAG1.index(DAG3[k][p])] + e*BFS.BFS(DAGS[k]-1,DAGS[DAG1.index(DAG3[k][p])]-1) > DAGT[k] - file[int(DAG1[k] - 1)][3]:#+ e*BFS.BFS(DAGS[k]-1,ssq-1):
                                cha = DAGT[DAG1.index(DAG3[k][p])] + e*BFS.BFS(DAGS[k]-1,DAGS[DAG1.index(DAG3[k][p])]-1) - DAGT[k] + file[int(DAG1[k] - 1)][3]# - e*BFS.BFS(DAGS[k]-1,ssq-1)

                                for kkk in range(len(clan[DAGS[k]-1])):
                                    if clan[DAGS[k]-1][kkk]>= DAGT[k]:
                                        clan[DAGS[k] - 1][kkk]=clan[DAGS[k]-1][kkk]+cha
                                        break
                                DAGT[k] = DAGT[k] + cha
                                zjstate[DAGS[k] - 1][sevf[DAGS[k] - 1].index(DAG1[k])] = zjstate[DAGS[k] - 1][sevf[DAGS[k] - 1].index(DAG1[k])] + cha
                                for jjj in range(len(crit)):
                                    if crit[jjj][1] == DAG1[k]:
                                        crit[jjj][0] = DAG3[k][p]
                        if Flag[k] == 6:
                            if DAGT[DAG1.index(DAG3[k][p])] + e*BFS.BFS(DAGS[k]-1,DAGS[DAG1.index(DAG3[k][p])]-1) > DAGT[k] - 2*cloud:
                                cha = DAGT[DAG1.index(DAG3[k][p])] + e*BFS.BFS(DAGS[k]-1,DAGS[DAG1.index(DAG3[k][p])]-1) - DAGT[k] + 2*cloud
                                DAGT[k] = DAGT[k] + cha
                                for jjj in range(len(crit)):
                                    if crit[jjj][1] == DAG1[k]:
                                        crit[jjj][0] = DAG3[k][p]

                    out.append([user_id, DAG1[k], DAGS[k], DAGT[k], Flag[k]])

                #DAG1.remove(DAG0[k])
                DAG2[k]=DAG2[k]-1
                hz = -1
                for l in range(len(DAGG)):
                    if DAGG[l][0]==DAG1[k]:
                        hz=DAGG[l][1]
                        break
                if hz==-1:
                    hz = v_id
                ii = DAG1.index(hz)
                DAG2[ii]=DAG2[ii]- 1
                #DAG3[ii].remove(DAG0[k])
            if 0 not in DAG2:
                # Alldelay = Alldelay + out[len(out)-1][3] + arou(user_id,out[len(out)-1][2]) - T
                out[len(out) - 1][3] = out[len(out)-1][3] + arou(user_id,out[len(out)-1][2]) - T
                break
        critll.append(crit)

    for i in range(len(state)):
        for j in range(len(state[i])):
            if state[i][j] != 0:
                if state[i][j] < slot:
                    state[i][j] = 0
                else:
                    state[i][j] = state[i][j] - slot

    for i in range(len(zjstate)):
        for j in range(len(zjstate[i])):
            if zjstate[i][j] != 0:
                if zjstate[i][j] < slot:
                    zjstate[i][j] = 0
                else:
                    zjstate[i][j] = zjstate[i][j] - slot


    sheets[T] = workbook.add_sheet('时刻{}'.format(T))
    for i in range(len(out)):
        for j in range(len(out[i])):
            sheets[T].write(i, j, out[i][j])
    workbook.save("Output PCDO.xls")
    print("时刻{}所有请求的关键路径为：".format(T),critll)

    for i in range(len(out)):
        #Alldelay = Alldelay + out[i][3]
        if out[i][4] == 1 or out[i][4] == 3:
            Hit = Hit + 1
        if out[i][4] == 2 or out[i][4] == 4:
            DelayHit = DelayHit + 1
        if (i+1)%DA == 0:
            Alldelay = Alldelay + out[i][3]

    T=T+slot


Avedelay = round(Alldelay*DA/(UD*T), 2)
Hit = "%.2f"%(float(Hit/(UD*T))*100)+"%"
DelayHit = "%.2f"%(float(DelayHit/(UD*T))*100)+"%"
print("总延迟为：{}".format(Alldelay))
print("平均总延迟为：{}".format(Avedelay))
print("命中率为：{}".format(Hit))
print("延迟命中率为：{}".format(DelayHit))






