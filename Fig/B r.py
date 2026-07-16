import matplotlib.pyplot as plt
from itertools import islice
import numpy as np

Type = 'incast'
workload = '60%'
distribution = 'CacheFollower'	#CacheFollower
size = 'small'	#small

#图片属性
fontsize_label = 24 	#坐标轴标签
fontsize_trick = 22 	#坐标轴刻度
fontsize_legend = 22 	#图例
width=0.5  #柱状图宽度

#图片大小
plt.rcParams['figure.figsize'] = (9.1, 6.0)
#调整图表与画布之间的间距
plt.subplots_adjust(left=0.145, bottom=0.128, top=0.9, right=0.88)

def outrr():

	rrr = [61.79,62.79,61.94,62.47,63.07,63.03,62.2,62.57,62.56]
	hit = [64.33,63.67,64.27,63.83,63.45,63.50,64.09,63.82,63.82]

	x = [1, 2, 3, 4, 5, 6, 7, 8, 9]

	#设置刻度
	plt.xticks([1, 2, 3, 4, 5, 6, 7, 8, 9], ['0.1','0.2','0.3','0.4','0.5','0.6','0.7','0.8','0.9'], fontsize=fontsize_trick, fontweight=550)
	plt.yticks([0, 20, 40, 60, 80, 100], [0, 20, 40, 60, 80, 100], fontsize=fontsize_trick, fontweight=550)
	plt.ylim(0,100)

	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight=550)
	plt.xlabel("β", fontsize=fontsize_label, fontweight=550)

	# plt.text(10.3, 50, "Hit Ratio(%)", fontsize=fontsize_label, fontweight=550, rotation=90, ha='center', va='center')


	# plt.plot(x, hit, label='Hit Ratio', linewidth=2, color='blue',  linestyle='--', marker='*', markersize=9, markerfacecolor='White')

	# 创建右侧 y 轴
	ax1 = plt.gca()  # 获取当前轴
	ax2 = ax1.twinx()  # 创建右侧共享 x 轴的新轴
	ax2.set_ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight=550)
	ax2.plot(x, hit, label='Hit Ratio', linewidth=2, color='blue', linestyle='--', marker='*', markersize=9,markerfacecolor='White')
	ax2.set_ylim(0, 100)
	ax2.tick_params(axis='y', labelsize=fontsize_trick, width=1.5)
	# 设置右侧 y 轴刻度样式
	for label in ax2.get_yticklabels():
		label.set_fontsize(fontsize_trick)
		label.set_fontweight(550)

	plt.bar(x, rrr, label='Average Delay', width=width, edgecolor='gray', facecolor='gray')

	plt.grid(axis='both', linestyle=":")

	# 设置图例
	legend = plt.legend(fontsize=fontsize_legend - 2, loc="upper center",bbox_to_anchor=(0.5, 1.0), frameon=False, ncol=3, handletextpad=1, columnspacing=3.0)

	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	# 保存图片
	#保存图片
	plt.savefig('out r.pdf', dpi=400,format="pdf")
	plt.show()


########################################################################################################################
outrr()