import matplotlib.pyplot as plt
import numpy as np

# 生成一些数据
x = np.linspace(0, 10, 100)
y = np.sin(x) * 1e7  # y轴数据较大，带有1e7的量级

# 创建图形
fig, ax = plt.subplots()

# 绘制曲线
ax.plot(x, y / 1e7)  # 将y数据缩放，使其以1, 2, 3, 4这种格式显示

# 设置y轴刻度为整数
ax.set_yticks([1, 2, 3, 4])

# 在图的右上角添加y轴的单位标签1e7
ax.text(0.05, 1.02, '1e7', transform=ax.transAxes, ha='right', va='center')

# 添加图形标题与标签
ax.set_title('Y-Axis with Multiplier Label')
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')

# 显示图形
plt.show()

