import matplotlib.pyplot as plt
from itertools import islice
import numpy as np
import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import seaborn as sns
from scipy import interpolate
from scipy.interpolate import UnivariateSpline
from scipy.ndimage import uniform_filter1d  # 用于滑动平均平滑




Type = 'incast'
workload = '60%'
distribution = 'CacheFollower'	#CacheFollower
size = 'small'	#small

#图片属性
fontsize_label = 24 	#坐标轴标签
fontsize_trick = 22 	#坐标轴刻度
fontsize_legend = 22 	#图例
width=0.2  #柱状图宽度

#图片大小
plt.rcParams['figure.figsize'] = (9.1, 6.0)
#调整图表与画布之间的间距
plt.subplots_adjust(left=0.128, bottom=0.13, top=0.9, right=0.95)

file = []  # 初始化一个空列表，用于存放第二列的数据
data = xlrd.open_workbook("file.xls")  # 打开xls文件
table = data.sheet_by_index(0)  # 按索引获取第一个工作表
for i in range(table.nrows):  # 遍历每一行
    line = table.cell_value(i, 1)  # 获取当前行第二列（索引1）的值
    file.append(line)  # 将该值添加到列表`file`中

user = []  # 初始化一个空列表，用于存放第二列的数据
data = xlrd.open_workbook("user.xls")  # 打开xls文件
table = data.sheet_by_index(0)  # 按索引获取第一个工作表
for i in range(table.nrows):  # 遍历每一行
    line = table.cell_value(i, 0)  # 获取当前行第二列（索引1）的值
    user.append(line)  # 将该值添加到列表`file`中

num = [0]*200

for i in range(len(user)):
    a = user[i]
    num[int(a-1)] = num[int(a-1)] + 1

data = num

#设置刻度
# plt.xticks([0,20,40,60,80,100,120,140],['0','2','4','6','8','10','12','14'],fontsize=20)
plt.xticks([0,40,80,120,160],['0','40','80','120','160'],fontsize=20, fontweight='bold')
plt.xlim(0,100)
plt.yticks(fontsize=fontsize_trick, fontweight='bold')
plt.ylim([0,1])


#设置坐标轴标签
plt.ylabel("CDF", fontsize=fontsize_label, fontweight='bold')
plt.xlabel("Number of File Requests", fontsize=fontsize_label, fontweight='bold')

# sns.kdeplot(num, cumulative=True)
# sns.ecdfplot(data=num, linestyle=':',  linewidth=4, legend=True)
# 使用 Seaborn 绘制 ECDF 图（只绘制数据点）
sns.ecdfplot(data=num, linewidth=3,legend=True)
# === 添加平滑线 ===
cdf_y = np.cumsum(num) / np.sum(num)              # 手动计算 CDF
x = np.arange(len(cdf_y))                          # 横轴是文件编号
smooth_y = uniform_filter1d(cdf_y, size=5)         # 滑动窗口平滑，size 越大越平滑

plt.plot(x, smooth_y, color='red', linewidth=3, label='Smoothed CDF')  # 绘制平滑曲线



# # 数据排序
# data_sorted = np.sort(num)
# # 计算累积分布
# p = np.arange(1, len(data_sorted) + 1) / len(data_sorted)
# # 插值（使用样条插值）
# spline = UnivariateSpline(data_sorted, p, s=1, k=3)  # k=3 表示三次样条
# xnew = np.linspace(np.min(data_sorted), np.max(data_sorted), num=len(data_sorted) * 100)
# ynew = spline(xnew)
# # 绘制平滑的 CDF 图
# plt.plot(xnew, ynew, linestyle='-', color='blue')


plt.grid(axis='both', linestyle=":")

#设置图例
plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
#保存图片
plt.savefig('out CDF.pdf', dpi=400,format="pdf")
plt.show()


