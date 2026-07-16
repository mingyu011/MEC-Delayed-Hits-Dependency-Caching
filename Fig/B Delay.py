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
width=0.25  #柱状图宽度
#图片大小
plt.rcParams['figure.figsize'] = (9.1, 6.0)
#调整图表与画布之间的间距
plt.subplots_adjust(left=0.138, bottom=0.135, top=0.8, right=0.95)

def out52():

	Cadag = [30.06, 33.41, 37.08, 39.82, 42.27]
	Bucket = [50.25, 51.22, 50.48, 53.92, 49.01]
	PCDO = [82.52, 82.6, 85.85, 89.91, 93.85]
	Random = [107.73, 108.83, 112.74, 122.61, 131.83]
	nobypass = [130.76, 145.36, 157.95, 181.1, 182.63]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['1','2','3','4','5'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 50, 100, 150, 200], [0, 50, 100, 150, 200], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,200)


	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Relaying Delay(ms)", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x + width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width, Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	# 获取图例句柄和标签
	handles, labels = plt.gca().get_legend_handles_labels()

	# 指定新的顺序（Cadag, Bucket, PCDO, Random, nobypass）
	new_order = [4, 2, 0, 3, 1]  # 调整顺序

	# 按新顺序重新排列
	handles = [handles[i] for i in new_order]
	labels = [labels[i] for i in new_order]

	# 设置图例，分两行显示（ncol=3）
	legend = plt.legend(handles, labels,
						fontsize=fontsize_legend - 2,
						loc="upper center",
						bbox_to_anchor=(0.5, 1.3),
						frameon=False,
						ncol=3,  # 3列布局
						handletextpad=0.5,
						columnspacing=1)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out52.pdf', dpi=400,format="pdf")
	plt.show()


def out62():

	Cadag = [23.62, 26.89, 30.06, 33.08, 36.16]
	Bucket = [44.95, 47.19, 50.25, 52.35, 58.79]
	PCDO = [58.49, 68.46, 82.52, 93.82, 105.85]
	Random = [67.14, 95.06, 107.73, 112.33, 118.91]
	nobypass = [112.01, 120.58, 130.76, 147.29, 167.1]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['130','150','170','190','210'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 50, 100, 150, 200], [0, 50, 100, 150, 200], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,200)


	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Fetching/Bypassing Delay(ms)", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x + width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width, Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	# 获取图例句柄和标签
	handles, labels = plt.gca().get_legend_handles_labels()

	# 指定新的顺序（Cadag, Bucket, PCDO, Random, nobypass）
	new_order = [4, 2, 0, 3, 1]  # 调整顺序

	# 按新顺序重新排列
	handles = [handles[i] for i in new_order]
	labels = [labels[i] for i in new_order]

	# 设置图例，分两行显示（ncol=3）
	legend = plt.legend(handles, labels,
						fontsize=fontsize_legend - 2,
						loc="upper center",
						bbox_to_anchor=(0.5, 1.3),
						frameon=False,
						ncol=3,  # 3列布局
						handletextpad=0.5,
						columnspacing=1)

	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out62.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################
out52()

