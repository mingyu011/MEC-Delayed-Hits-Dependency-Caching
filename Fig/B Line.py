import matplotlib.pyplot as plt
from itertools import islice
import random

# 图片属性
fontsize_label = 24  # 坐标轴标签
fontsize_trick = 22  # 坐标轴刻度
fontsize_legend = 22  # 图例
lw = 3  # 线条的宽度

# 图片大小
plt.rcParams['figure.figsize'] = (9.1, 6.0)
# plt.ylim(-1e8,2e10)
# 调整图表与画布之间的间距
# plt.subplots_adjust(left=0.15, bottom=0.15, right=0.9, top=0.86, wspace=0.2, hspace=0.2)
plt.subplots_adjust(left=0.138, bottom=0.128, top=0.8, right=0.95)

def out13():

    X = [1, 2, 3, 4, 5]
    Cadag = [52.48, 48.64, 43.66, 38.19, 35.59]
    Bucket = [21.62, 25.29, 16.46, 18.38, 13.76]
    PCDO = [50.48, 50.21, 50.06, 50.05, 49.92]
    Random = [2.10, 2.14, 1.43, 1.38, 1.06]
    nobypass = [29.62, 26.57, 22.69, 20.19, 19.39]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], [3, 4, 5, 6, 7], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Number of Requests", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out13.pdf", dpi=400, format="pdf")
    plt.show()


def out14():

    X = [1, 2, 3, 4, 5]
    Cadag = [2.86, 2.79, 2.17, 2.19, 2.37]
    Bucket = [7.52, 9.14, 12.57, 17.05, 17.43]
    PCDO = [0.00, 0.00, 0.00, 0.00, 0.00]
    Random = [1.14, 2.79, 2.46, 3.76, 3.59]
    nobypass = [9.33, 10.57, 12.06, 12.29, 13.47]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], [3, 4, 5, 6, 7], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 50)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Number of Requests", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out14.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################


def out23():

    X = [1, 2, 3, 4, 5]
    Cadag = [36.29, 43.09, 43.66, 47.31, 47.83]
    Bucket = [14.97, 20.29, 16.46, 9.49, 2.11]
    PCDO = [28.51, 38.80, 50.06, 60.46, 64.69]
    Random = [1.83, 1.60, 1.43, 1.26, 1.09]
    nobypass = [21.03, 25.77, 22.69, 25.43, 27.77]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], [3, 4, 5, 6, 7], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Length of Dependency Chain", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out23.pdf", dpi=400, format="pdf")
    plt.show()


def out24():

    X = [1, 2, 3, 4, 5]
    Cadag = [1.49, 1.20, 2.17, 3.31, 3.26]
    Bucket = [10.06, 13.31, 12.57, 2.34, 0.00]
    PCDO = [0.00, 0.00, 0.00, 0.00, 0.00]
    Random = [1.49, 1.31, 2.46, 3.89, 4.51]
    nobypass = [7.09, 8.06, 12.06, 16.91, 27.03]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], [3, 4, 5, 6, 7], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 50)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Length of Dependency Chain", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out24.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################


def out33():

    X = [1, 2, 3, 4, 5]
    Cadag = [32.46, 37.03, 43.66, 48.34, 53.20]
    Bucket = [13.60, 18.97, 16.46, 21.37, 22.63]
    PCDO = [37.37, 43.20, 50.06, 52.34, 57.37]
    Random = [0.80, 1.09, 1.43, 1.60, 2.51]
    nobypass = [12.29, 16.97, 22.69, 24.51, 29.83]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['20','25','30','35','40'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Number of Servers", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out33.pdf", dpi=400, format="pdf")
    plt.show()


def out34():

    X = [1, 2, 3, 4, 5]
    Cadag = [2.63, 2.34, 2.17, 2.46, 2.91]
    Bucket = [19.14, 19.20, 12.57, 12.74, 12.51]
    PCDO = [0.00, 0.00, 0.00, 0.00, 0.00]
    Random = [3.31, 3.26, 2.46, 2.74, 2.17]
    nobypass = [11.14, 11.60, 12.06, 12.80, 11.77]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['20','25','30','35','40'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 50)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Number of Servers", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out34.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################


def out43():

    X = [1, 2, 3, 4, 5]
    Cadag = [34.86, 40.91, 43.66, 46.80, 46.80]
    Bucket = [0.00, 6.23, 16.46, 26.91, 23.60]
    PCDO = [32.29, 41.89, 50.06, 58.51, 63.60]
    Random = [0.29, 0.69, 1.43, 1.43, 2.29]
    nobypass = [16.97, 19.71, 22.69, 24.80, 26.74]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['400','500','600','700','800'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Cache Size", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out43.pdf", dpi=400, format="pdf")
    plt.show()


def out44():

    X = [1, 2, 3, 4, 5]
    Cadag = [2.29, 2.80, 2.17, 2.40, 2.11]
    Bucket = [0.00, 2.69, 12.57, 10.97, 12.11]
    PCDO = [0.00, 0.00, 0.00, 0.00, 0.00]
    Random = [2.46, 2.80, 2.46, 2.80, 2.86]
    nobypass = [8.97, 11.37, 12.06, 12.23, 13.71]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['400','500','600','700','800'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 50)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Cache Size", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out44.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################

def out53():

    X = [1, 2, 3, 4, 5]
    Cadag = [43.66, 40.06, 33.94, 22.80, 22.00]
    Bucket = [16.46, 15.71, 21.43, 21.71, 17.83]
    PCDO = [50.06, 50.06, 50.06, 50.06, 50.06]
    Random = [1.43, 1.60, 1.31, 0.97, 1.43]
    nobypass = [22.69, 20.74, 18.51, 11.49, 11.54]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['1','2','3','4','5'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Relaying Delay(ms)", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out53.pdf", dpi=400, format="pdf")
    plt.show()


def out54():

    X = [1, 2, 3, 4, 5]
    Cadag = [2.17, 2.29, 2.40, 2.34, 2.34]
    Bucket = [12.57, 11.37, 16.23, 13.77, 14.40]
    PCDO = [0.00, 0.00, 0.00, 0.00, 0.00]
    Random = [2.46, 2.51, 2.97, 2.97, 2.63]
    nobypass = [12.06, 11.89, 12.86, 11.49, 11.60]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['1','2','3','4','5'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 50)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Relaying Delay(ms)", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out54.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################


def out63():

    X = [1, 2, 3, 4, 5]
    Cadag = [46.23, 45.60, 43.66, 43.31, 42.97]
    Bucket = [25.71, 24.80, 16.46, 21.31, 19.83]
    PCDO = [50.06, 50.06, 50.06, 50.06, 50.06]
    Random = [2.51, 1.89, 1.43, 1.43, 1.37]
    nobypass = [21.83, 22.46, 22.69, 21.77, 22.46]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['5','6','7','8','9'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Fetching/Bypassing Delay(ms)", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out63.pdf", dpi=400, format="pdf")
    plt.show()


def out64():

    X = [1, 2, 3, 4, 5]
    Cadag = [1.54, 1.60, 2.17, 2.34, 2.80]
    Bucket = [10.69, 11.54, 12.57, 14.63, 15.89]
    PCDO = [0.00, 0.00, 0.00, 0.00, 0.00]
    Random = [2.69, 2.80, 2.46, 2.86, 2.11]
    nobypass = [12.06, 11.20, 12.06, 12.97, 12.46]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['5','6','7','8','9'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 50)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Fetching/Bypassing Delay(ms)", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Bucket, label='Bucket', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, PCDO, label='PCDO', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Random, label='Random', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, nobypass, label='Cadag w/o bypass', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadag, label='Cadag', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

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

    plt.savefig("out64.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################
out63()



