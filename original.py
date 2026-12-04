#3D空间内的闪烁星星动画
%matplotlib auto
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
plt.rcParams['font.sans-serif'] = ['simhei']

fig = plt.figure()
ax_3d = fig.add_subplot(projection="3d")
x = np.random.randint(0,40,30)
y = np.random.randint(0,40,30)
z = np.random.randint(0,40,30)
stars = ax_3d.scatter(x,y,z,marker = '*',c="y",s=180,linewidth=1)
def animate(frame):
    if frame%2:
        color = 'y'
    elif frame%3:
        color = 'r'
    else:
        color = "w"
    stars.set_color(color)
    return stars
ani = FuncAnimation(fig=fig,func=animate,frames=180,interval=10)

                   

plt.show(block=True)
