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

def weight(s, f, l):
    aggdelay = 0
    s = int(s)
    f = int(f)
    #print(s)
    #print(f)
    if f+1 not in sevf[s]:
        fscumdelay[s][f] = fscumdelay[s][f] + l
        sfetchingnum[s] = sfetchingnum[s] + 1
    if f+1 in sevf[s]:# and state[s][findx(sevf[s],f+1)] != 0:
        fscumdelay[s][f] = fscumdelay[s][f] +l
    """if f+1 in sevf[s] and state[s][findx(sevf[s],f+1)] == 0:
        fscumdelay[s][f] = fscumdelay[s][f] + zf[f]"""

    if sfetchingnum[s] != 0:
        aggdelay = round(fscumdelay[s][f]/sfetchingnum[s],2)
    if sfetchingnum[s] == 0:
        aggdelay = fscumdelay[s][f]
    #aggdelay = fscumdelay[s][f]
    #print(l)
    #print(fscumdelay[s][f])
    #print(sfetchingnum[s])
    #print(aggdelay)
    fsweight[s][f] = (1-r)*aggdelay + r*zf*zf
    #print(fsweight[s][f])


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

def nodel(T,tsend,sq,mm,vv):
    # 当前时间T ，前置任务计算结束时间tsend ，前置任务处理的服务器sq ， 当前请求的用户mm， 当前用户请求的子任务vv
    tsend = int(tsend)
    sq = int(sq)
    mm = int(mm)
    vv = int(vv)
    global zf,cloud
    ss=sq      #当前任务处理的预计服务器ss
    cv = file[vv - 1][3]  # 计算时延
    tv = cloud-cv  #传输时延
    wv = cloud  #等待时延
    tt = tsend+cloud  #当前任务开始处理时间
    flagg = 0
    aa = min(clan[sq - 1]) #前置任务最快计算完成的时刻
    L=0

#本地处理结果
    if vv in sevf[ss-1] and state[ss-1][findx(sevf[ss-1],vv)] == 0:  #判断本地服务器是否有存储子任务的服务
        tsend = max(tsend,T+arou(mm,sq))
        if max(aa,tsend)<=tt:
            tt = max(aa,tsend)
        flagg = 1  # 将所有能在本地处理的用户请求flag置为1

#本地延迟命中处理结果
    if vv in sevf[ss-1] and state[ss-1][findx(sevf[ss-1],vv)] != 0:  #判断本地服务器是否有存储子任务的服务
        tsend = max(tsend, T + arou(mm, sq))
        if max(T+state[ss-1][findx(sevf[ss-1],vv)],tsend,aa) <= tt:
            tt = max(T+state[ss-1][findx(sevf[ss-1],vv)],tsend,aa)
        flagg = 2  # 将所有能在本地延迟处理的用户请求flag置为2

#中继处理结果
    # 判断服务器群中是否有满足条件的中继情况
    fins = []
    finl = []
    for j in range(len(sever)):
        if vv in sevf[j] and state[j][findx(sevf[j],vv)] == 0:        #判断所有服务器是否有存储所请求文件
            fins.append(j)
        if vv in sevf[j] and state[j][findx(sevf[j],vv)] != 0:        #判断所有服务器是否有存储所请求文件延迟命中
            finl.append(j)
    if len(fins) != 0:
        #调用BFS文件中函数计算最短路径
        for i in range(len(fins)):
            tsend = max(tsend, T + arou(mm, fins[i]+1))
            if max(tsend+e*BFS.BFS(fins[i],sq-1),min(clan[fins[i]]))<tt:
                tt=max(tsend+e*BFS.BFS(fins[i],sq-1),min(clan[fins[i]]))
                ss=fins[i]+1
                # tv = e*BFS.BFS(fins[i],sq-1)
                # wv = min(clan[fins[i]])
                flagg = 3

#中继延迟处理结果
    if len(finl) != 0:
        #调用BFS文件中函数计算最短路径
        for i in range(len(finl)):
            tsend = max(tsend, T + arou(mm, finl[i] + 1))
            if max(tsend+e*BFS.BFS(finl[i],sq-1),T+state[finl[i]][findx(sevf[finl[i]],vv)],min(clan[finl[i]]))<tt:
                tt=max(tsend+e*BFS.BFS(finl[i],sq-1),T+state[finl[i]][findx(sevf[finl[i]],vv)],min(clan[finl[i]]))
                ss = finl[i] + 1
                # tv = e*BFS.BFS(finl[i],sq-1)
                # wv = min(clan[finl[i]])
                flagg = 4

#更新参数
    if flagg==1:
        out.append([mm,vv,sq,tt+cv,flagg])
        clan[sq - 1][clan[sq - 1].index(min(clan[sq - 1]))] = tt+cv
        zjstate[sq-1][findx(sevf[sq-1],vv)] = tt+cv-T
        weight(sq - 1, vv - 1, tt+cv-T)

    if flagg==2:
        out.append([mm,vv,sq,tt+cv,flagg])
        clan[sq - 1][clan[sq - 1].index(min(clan[sq - 1]))] = tt+cv
        zjstate[sq - 1][findx(sevf[sq - 1], vv)] = tt + cv - T
        weight(sq - 1, vv - 1, tt+cv-T)

    if flagg==3:
        out.append([mm,vv,ss,tt+cv,flagg])
        clan[ss - 1][clan[ss - 1].index(min(clan[ss - 1]))] = tt + cv
        zjstate[ss - 1][findx(sevf[ss - 1], vv)] = tt + cv - T
        weight(ss - 1, vv - 1, tt + cv - T)

    if flagg==4:
        out.append([mm,vv,ss,tt+cv,flagg])
        clan[ss - 1][clan[ss - 1].index(min(clan[ss - 1]))] = tt + cv
        zjstate[ss - 1][findx(sevf[ss - 1], vv)] = tt + cv - T
        weight(ss - 1, vv - 1, tt + cv - T)

#获取绕过处理结果
    if flagg == 0:
        credit = []
        delet = []
        deletnum = []
        fuben = copy.deepcopy(sevf[sq - 1])
        fuben.append(vv)
        state2 = copy.deepcopy(state[sq - 1])
        # state2.append(fsweight[int(minflags-1)][int(user[m][3]-1)])
        state2.append(0)
        state3 = copy.deepcopy(zjstate[sq - 1])
        state3.append(0)
        for i in range(len(fuben) - 1):
            credit.append(fsweight[int(sq - 1)][int(fuben[i] - 1)])
        if fsweight[int(sq - 1)][int(vv - 1)] == 0:
            credit.append(zf)
        else:
            credit.append(fsweight[int(sq - 1)][int(vv - 1)])
        allfetch = 0
        while sizef(fuben) > sever[int(sq - 1)][3]:
            for i in range(len(credit)-1):
                if credit[i] > 0:
                    det = round(credit[i] / file[int(fuben[i] - 1)][1], 10)
                    break
            for i in range(len(fuben)-1):
                if credit[i] > 0:
                    if det >= round(credit[i] / file[int(fuben[i] - 1)][1], 10):
                        det = round(credit[i] / file[int(fuben[i] - 1)][1], 10)
                else:
                    continue
            for i in range(len(credit)-1):
                credit[i] = round(credit[i] - det * file[int(fuben[i] - 1)][1], 2)
            for i in range(len(fuben)-1):
                if credit[i] <= 0 and max(state2[i],state3[i])==0:
                    delet.append(fuben[i])
                    credit.pop(i)
                    fuben.pop(i)
                    state2.pop(i)
                    state3.pop(i)
                    break


            if sizef(fuben) > sever[int(sq - 1)][3]:
                ff = 0
                for i in range(len(fuben)-1):
                    if state2[i] == 0 and state3[i] == 0:
                        ff = 1
                        break

                if ff == 0:
                    mt = max(state2[0],state3[0])
                    xi = 0
                    for i in range(len(fuben) - 1):
                        if mt > max(state2[i],state3[i]):
                            mt = max(state2[i],state3[i])
                            xi = i
                    delet.append(fuben[xi])
                    credit.pop(xi)
                    fuben.pop(xi)
                    state2.pop(xi)
                    state3.pop(xi)



# #绕过策略
#         if vv not in fuben or (allfetch == 1 and sizef(fuben) > sever[int(sq - 1)][3]):
#             flagg = 6
#             tt=tsend + 2*cloud
#             out.append([mm, vv, sq, tt, flagg])

# 获取策略
#         if vv in fuben:
        mzj=[0]
        while len(delet) != 0:
            for i in range(len(sevf[sq - 1])):
                if sevf[sq - 1][i] in delet:
                    delet.remove(sevf[sq - 1][i])
                    mzj.append(max(state[sq - 1][i],zjstate[sq - 1][i]))
                    sevf[sq - 1].pop(i)
                    state[sq - 1].pop(i)
                    zjstate[sq - 1].pop(i)
                    break
        sevf[sq - 1].append(vv)
        state[int(sq - 1)].append(max(mzj)+zf)
        tsend = max(tsend, T + arou(mm, sq))
        tt=max(tsend,T+max(mzj)+zf,aa)
        zjstate[sq - 1].append(tt+cv-T)
        clan[sq - 1][clan[sq - 1].index(min(clan[sq - 1]))] = tt + cv
        flagg = 5
        out.append([mm, vv, sq, tt+cv, flagg])
        weight(sq - 1, vv - 1, tt+cv)

    # TTT1 = out[len(out) - 1][2]
    # TTT2 = out[len(out) - 1][3]
    # TTT3 = out[len(out) - 1][4]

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
        for j in range(len(DAGG)):
            if DAGG[j][0] not in DAG1:
                DAG1.append(DAGG[j][0])
                DAG2.append(0)
                DAG3.append([])
            if DAGG[j][1] not in DAG1:
                DAG1.append(DAGG[j][1])
                DAG2.append(1)
                DAG3.append([DAGG[j][0]])
                continue
            if DAGG[j][1] in DAG1:
                DAG2[DAG1.index(DAGG[j][1])] = DAG2[DAG1.index(DAGG[j][1])] + 1
                DAG3[DAG1.index(DAGG[j][1])].append(DAGG[j][0])

        DAGT = [-1]*len(DAG1)   #存储计算结束时间
        DAGS = [-1]*len(DAG1)   #存储处理服务器
        Flag = [-1] * len(DAG1)  # 存储标志位
        crit = []       #存储关键路径

        while True:
            Lis = []
            for m in range(len(DAG1)):
                if DAG2[m] == 0:
                    Lis.append(m)
            for n in range(len(Lis)):
                k = Lis[n]
                if len(DAG3[k]) == 0:
                    nodel(T, T, around[user_id - 1][0], user_id, DAG1[k])
                    DAGS[k] = out[len(out) - 1][2]
                    DAGT[k] = out[len(out) - 1][3]
                    Flag[k] = out[len(out) - 1][4]
                if len(DAG3[k]) != 0:
                    tsen = 0
                    ssq = 0
                    cha = 0
                    flagt = 0
                    #首先找出所有前置节点都计算结束时间最晚的节点将其作为关键路径节点
                    for p in range(len(DAG3[k])):
                        if DAGT[DAG1.index(DAG3[k][p])] > tsen:
                            tsen = DAGT[DAG1.index(DAG3[k][p])]
                            ssq = DAGS[DAG1.index(DAG3[k][p])]
                            flagt = DAG3[k][p]
                            # if ssq == 1000:
                            #     for q in range(len(crit)):
                            #         if crit[q][1] == DAG3[k][p]:
                            #             ssq = DAGS[DAG1.index(crit[q][0])]
                    crit.append([flagt,DAG1[k]])
                    nodel(T, tsen, ssq, user_id, DAG1[k])
                    DAGS[k] = out[len(out) - 1][2]
                    DAGT[k] = out[len(out) - 1][3]
                    Flag[k] = out[len(out) - 1][4]

                    #计算所有前置节点计算结束延迟加上到当前服务器的中继延迟是否比已经做出的策略中的开始计算延迟长，如果是则整个关键路径时间后延
                    for p in range(len(DAG3[k])):
                        if Flag[k] != 6:
                            if DAGT[DAG1.index(DAG3[k][p])] + e*BFS.BFS(DAGS[k]-1,DAGS[DAG1.index(DAG3[k][p])]-1) > DAGT[k] - file[int(DAG1[k] - 1)][3]:#+ e*BFS.BFS(DAGS[k]-1,ssq-1):
                                cha = DAGT[DAG1.index(DAG3[k][p])] + e*BFS.BFS(DAGS[k]-1,DAGS[DAG1.index(DAG3[k][p])]-1) - DAGT[k] + file[int(DAG1[k] - 1)][3]# - e*BFS.BFS(DAGS[k]-1,ssq-1)
                                DAGT[k] = DAGT[k] + cha
                                out[len(out)-1][3] = DAGT[k]
                                clan[DAGS[k]-1][clan[DAGS[k] - 1].index(DAGT[k]-cha)] = DAGT[k]
                                zjstate[DAGS[k] - 1][sevf[DAGS[k] - 1].index(DAG1[k])] = zjstate[DAGS[k] - 1][sevf[DAGS[k] - 1].index(DAG1[k])] + cha
                                crit[len(crit)-1][0] =  DAG3[k][p]
                        if Flag[k] == 6:
                            if DAGT[DAG1.index(DAG3[k][p])] + e*BFS.BFS(DAGS[k]-1,DAGS[DAG1.index(DAG3[k][p])]-1) > DAGT[k] - 2*cloud:
                                cha = DAGT[DAG1.index(DAG3[k][p])] + e*BFS.BFS(DAGS[k]-1,DAGS[DAG1.index(DAG3[k][p])]-1) - DAGT[k] + 2*cloud
                                DAGT[k] = DAGT[k] + cha
                                out[len(out)-1][3] = DAGT[k]
                                crit[len(crit)-1][0] =  DAG3[k][p]

                #DAG1.remove(DAG0[k])
                DAG2[k]=DAG2[k]-1
                hz = 0
                for l in range(len(DAGG)):
                    if DAGG[l][0]==DAG1[k]:
                        hz=DAGG[l][1]
                        break
                if hz==0:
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
    workbook.save("Output.xls")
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






