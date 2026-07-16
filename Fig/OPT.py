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
plt.subplots_adjust(left=0.16, bottom=0.133, top=0.8, right=0.95)

def outOPT1():

	Cala = [1008, 1175, 1361, 1331, 1541]
	Camul = [1212, 1268, 1307, 1522, 1401]
	LRU_MAD = [1460,1529,1839,1526,1724]
	OPT = [686, 736, 786, 836, 886]
	Cadle = [796, 846, 896, 946, 996]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['10','15','20','25','30'],fontsize=fontsize_trick, fontweight=550)
	plt.yticks([0, 400, 800, 1200, 1600, 2000], ["0", "0.4", "0.8", "1.2", "1.6", "2"], fontsize=fontsize_trick, fontweight=550)
	plt.ylim(0,2000)


	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight=550)
	plt.xlabel("Per-hop Relaying Delay(ms)", fontsize=fontsize_label, fontweight=550)

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange', facecolor='white')
	plt.bar(x + width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, OPT, label='OPT', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	#plt.bar(x+6*width,F_PFC_HPCC, label='F-PFC+HPCC', hatch='-', width=width, edgecolor='lightcoral', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out OPT relay.pdf', dpi=400,format="pdf")
	plt.show()


def outOPT2():

	Cala = [1305, 1495, 1845, 1715, 2260]
	Camul = [2000, 1850, 2030, 2210, 1920]
	LRU_MAD = [1070,1400,1610,1710,2100]
	OPT = [730, 920, 1080, 1250, 1430]
	Cadle = [890, 1010, 1140, 1290, 1450]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['50','70','90','110','130'],fontsize=fontsize_trick, fontweight=550)
	plt.yticks([0, 400, 800, 1200, 1600, 2000], ["0", "0.4", "0.8", "1.2", "1.6", "2"], fontsize=fontsize_trick, fontweight=550)
	plt.ylim(0,2300)


	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight=550)
	plt.xlabel("Fetching Delay(ms)", fontsize=fontsize_label, fontweight=550)

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange', facecolor='white')
	plt.bar(x + width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, OPT, label='OPT', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out OPT fetch.pdf', dpi=400,format="pdf")
	plt.show()


def outOPT3():

	Cala = [1098, 1361, 1327, 1297, 1468]
	Camul = [1172, 1307, 1427, 1695, 2125]
	LRU_MAD = [1418,1556,1650,1790,1853]
	OPT = [786, 786, 786, 786, 786]
	Cadle = [876, 896, 916, 936, 956]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['130','150','170','190','210'],fontsize=fontsize_trick, fontweight=550)
	plt.yticks([0, 400, 800, 1200, 1600, 2000], ["0", "0.4", "0.8", "1.2", "1.6", "2"], fontsize=fontsize_trick, fontweight=550)
	plt.ylim(0,2300)


	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight=550)
	plt.xlabel("Bypassing Delay(ms)", fontsize=fontsize_label, fontweight=550)

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange', facecolor='white')
	plt.bar(x + width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, OPT, label='OPT', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out OPT bypass.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################
outOPT1()

