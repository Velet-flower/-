"""3D 星空看板

30 颗星随机分布在 40×40×40 的三维空间里，逐帧切换颜色黄 / 红 / 白，
视角缓慢自转；鼠标拖动可以任意旋转、滚轮缩放。

运行：python starfield.py      需要 matplotlib + numpy
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.rcParams['font.sans-serif'] = ['SimHei']   # 中文标题不乱码
plt.rcParams['axes.unicode_minus'] = False

ROTATE = True      # 视角自动缓慢自转；手动拖动时以鼠标为准
BG     = "#08101f" # 夜空底色
INK    = "#8fa4c8" # 坐标轴文字颜色

fig = plt.figure(figsize=(6.4, 5.0), facecolor=BG)
ax_3d = fig.add_subplot(projection="3d")
ax_3d.set_facecolor(BG)
fig.subplots_adjust(left=0.0, right=1.0, bottom=0.02, top=0.9)

# 三个坐标面刷成半透明的深蓝，避免默认浅灰面板压不住底色
for axis in (ax_3d.xaxis, ax_3d.yaxis, ax_3d.zaxis):
    axis.pane.set_facecolor("#0d1730")
    axis.pane.set_edgecolor("#1c2a4a")
    # 3D 轴的网格色不在 ax.grid() 里，要改 _axinfo 才生效
    axis._axinfo['grid'].update({'color': "#1f2d4d", 'linewidth': 0.6})
ax_3d.tick_params(colors=INK, labelsize=9)

x = np.random.randint(0, 40, 30)
y = np.random.randint(0, 40, 30)
z = np.random.randint(0, 40, 30)

stars = ax_3d.scatter(x, y, z, marker='*', c="y", s=180, linewidth=1)

ax_3d.set_xlabel("X", color=INK)
ax_3d.set_ylabel("Y", color=INK)
ax_3d.set_zlabel("Z", color=INK)
ax_3d.set_title("3D 星空分布 · 30 颗星", fontsize=13, pad=14, color="#e8eefc")

# 每轴 5 格，网格稀疏一些画面更干净
ticks = np.arange(0, 41, 10)
ax_3d.set_xticks(ticks)
ax_3d.set_yticks(ticks)
ax_3d.set_zticks(ticks)


def animate(frame):
    if frame % 2:
        color = 'y'
    elif frame % 3:
        color = 'r'
    else:
        color = "w"
    stars.set_color(color)

    if ROTATE:
        ax_3d.view_init(elev=20, azim=frame * 2)

    return stars,


ani = FuncAnimation(fig=fig, func=animate, frames=180, interval=40)
plt.show(block=True)
