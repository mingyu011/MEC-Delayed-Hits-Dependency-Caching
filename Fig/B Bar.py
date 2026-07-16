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
plt.subplots_adjust(left=0.145, bottom=0.128, top=0.8, right=0.95)

def out11():

	Cadag = [5792,8069,10520,12934,15417]
	Bucket = [9158,14093,17588,24255,27550]
	PCDO = [9029,17461,28883,43407,62496]
	Random = [11734,22081,37707,55182,77201]
	nobypass = [15670,29985,45767,74276,108068]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['3','4','5','6','7'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 20000, 40000, 60000, 80000, 100000, 120000], ["0", "20", "40", "60", "80", "100", "120"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,120000)

	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Number of Requests", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x+width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out11.pdf', dpi=400,format="pdf")
	plt.show()


def out12():

	Cadag = [27.58, 28.82, 30.06, 30.8, 31.46]
	Bucket = [43.61, 50.33, 50.25, 57.75, 56.22]
	PCDO = [43, 62.36, 82.52, 103, 127.54]
	Random = [55.88, 78.86, 107.73, 131.39, 157.55]
	nobypass = [74.62, 107.09, 130.76, 176.85, 220.55]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['3','4','5','6','7'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 50, 100, 150, 200, 250], [0, 50, 100, 150, 200, 250], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,250)

	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Number of Requests", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x + width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out12.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################

def out21():

	Cadag = [7512, 10857, 10520, 20213, 26233]
	Bucket = [11038, 16422, 17588, 29178, 43932]
	PCDO = [9732, 10632, 28883, 35287, 72706]
	Random = [10420, 15650, 37707, 46602, 78783]
	nobypass = [13629, 23617, 45767, 79448, 126997]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['3','4','5','6','7'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 20000, 40000, 60000, 80000, 100000, 120000], ["0", "20", "40", "60", "80", "100", "120"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,130000)

	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Length of Dependency Chain", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x+width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out21.pdf', dpi=400,format="pdf")
	plt.show()


def out22():

	Cadag = [21.46, 31.02, 30.06, 57.75, 74.95]
	Bucket = [31.54, 46.92, 50.25, 83.37, 125.52]
	PCDO = [27.81, 30.38, 82.52, 100.82, 207.73]
	Random = [29.77, 44.71, 107.73, 133.15, 225.09]
	nobypass = [38.94, 67.48, 130.76, 226.99, 362.85]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['3','4','5','6','7'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 100, 200, 300, 400], [0, 100, 200, 300, 400], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,400)

	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Length of Dependency Chain", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x + width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out22.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################


def out31():

	Cadag = [11149, 10945, 10520, 10124, 9643]
	Bucket = [19753, 17661, 17588, 17503, 17889]
	PCDO = [28470, 26799, 28883, 30143, 30449]
	Random = [46721, 38116, 37707, 25974, 24310]
	nobypass = [68928, 54781, 45767, 37141, 36687]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['20','25','30','35','40'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 20000, 40000, 60000, 80000], ["0", "20", "40", "60", "80"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,80000)

	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Number of Servers", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x+width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out31.pdf', dpi=400,format="pdf")
	plt.show()


def out32():

	Cadag = [31.85, 31.27, 30.06, 28.93, 27.55]
	Bucket = [56.44, 50.46, 50.25, 50.01, 51.11]
	PCDO = [81.34, 76.57, 82.52, 86.12, 87]
	Random = [133.49, 108.9, 107.73, 74.21, 69.46]
	nobypass = [196.94, 156.52, 130.76, 106.12, 104.82]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['20','25','30','35','40'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 50, 100, 150, 200], [0, 50, 100, 150, 200], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,200)

	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Number of Servers", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x + width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out32.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################


def out41():

	Cadag = [11595, 10698, 10520, 9962, 9904]
	Bucket = [26775, 22765, 17588, 18634, 19368]
	PCDO = [20249, 22627, 28883, 31708, 28755]
	Random = [43949, 41388, 37707, 28279, 27062]
	nobypass = [95842, 63876, 45767, 37938, 33440]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['400','500','600','700','800'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 20000, 40000, 60000, 80000, 100000], ["0", "20", "40", "60", "80", "100"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,100000)

	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Cache Size", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x+width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out41.pdf', dpi=400,format="pdf")
	plt.show()


def out42():

	Cadag = [33.13, 30.57, 30.06, 28.46, 28.3]
	Bucket = [76.5, 65.04, 50.25, 53.24, 55.34]
	PCDO = [57.85, 64.65, 82.52, 90.59, 82.16]
	Random = [125.57, 118.25, 107.73, 80.8, 77.32]
	nobypass = [273.83, 182.5, 130.76, 108.39, 95.54]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['400','500','600','700','800'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 50, 100, 150, 200, 250, 300], [0, 50, 100, 150, 200, 250, 300], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,300)

	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Cache Size", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x + width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out42.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################

def out51():

	Cadag = [10520, 11695, 12978, 13938, 14796]
	Bucket = [17588, 17926, 17667, 18873, 17153]
	PCDO = [28883, 28909, 30048, 31468, 32847]
	Random = [37707, 38089, 39460, 42914, 46139]
	nobypass = [45767, 50877, 55281, 63386, 63921]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['1','2','3','4','5'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 20000, 40000, 60000, 80000], ["0", "20", "40", "60", "80"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,80000)

	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Relaying Delay(ms)", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x+width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out51.pdf', dpi=400,format="pdf")
	plt.show()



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

########################################################################################################################

def out61():

	Cadag = [8267, 9413, 10520, 11577, 12655]
	Bucket = [15731, 16516, 17588, 18321, 20578]
	PCDO = [20471, 23961, 28883, 32838, 37049]
	Random = [23500, 33270, 37707, 39316, 41620]
	nobypass = [39205, 42204, 45767, 51553, 58484]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['5','6','7','8','9'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 15000, 30000, 45000, 60000], ["0", "15", "30", "45", "60"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,60000)

	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Fetching/Bypassing Delay(ms)", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x+width, Bucket, label='Bucket', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, PCDO, label='PCDO', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, Random, label='Random', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,nobypass, label='Cadag w/o bypass', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width,Cadag, label='Cadag', hatch='////', width=width, edgecolor='red', facecolor='white')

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
	plt.savefig('out61.pdf', dpi=400,format="pdf")
	plt.show()


def out62():

	Cadag = [23.62, 26.89, 30.06, 33.08, 36.16]
	Bucket = [44.95, 47.19, 50.25, 52.35, 58.79]
	PCDO = [58.49, 68.46, 82.52, 93.82, 105.85]
	Random = [67.14, 95.06, 107.73, 112.33, 118.91]
	nobypass = [112.01, 120.58, 130.76, 147.29, 167.1]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['5','6','7','8','9'],fontsize=fontsize_trick, fontweight='bold')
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

out62()

