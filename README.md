# 3D 星空看板

30 颗星随机撒在 40×40×40 的三维空间里，逐帧在**黄 / 红 / 白**之间切换颜色，视角缓慢自转；用鼠标拖动可以任意旋转、滚轮缩放。

![演示](demo.gif)

## 怎么做的

- 坐标：`np.random.randint(0, 40, 30)` 各生成 30 个 x / y / z 值，落点范围 0–40
- 画星：`ax_3d.scatter(x, y, z, marker='*', s=180, c='y')` 把每个点画成五角星
- 动画：`FuncAnimation(frames=180, interval=40)` 每 40ms 回调一次 `animate(frame)`，按帧号决定颜色
  - 奇数帧 → 黄
  - 偶数帧且能被 3 整除 → 白
  - 其余 → 红
- 自转：同一个回调里 `view_init(elev=20, azim=frame * 2)`，每帧转 2°，180 帧正好转一圈

## 跑起来

```bash
pip install matplotlib numpy
python starfield.py
```

窗口弹出后动画一直播，**左键拖动旋转、滚轮缩放**。

想固定视角，把文件里的 `ROTATE = False` 关掉自转即可。

## 关于配色

最初的白底版本里，`color = "w"` 那一支会把星点刷成白色，而底色也是白的 —— 那几帧星星直接隐身了。所以这里把底色换成夜空深蓝，白星点才立得住；网格、刻度、坐标文字同步调暗，避免抢星星的视线。

星点逻辑一行没改，只调了配色和视角。原始练习稿保留在 `original.py`，可以直接对照。

## 环境

Python 3.13 · matplotlib 3.11 · numpy 2.5

标题用 SimHei 字体（Windows 自带）；macOS / Linux 请把 `plt.rcParams['font.sans-serif']` 换成 `PingFang SC` 或 `Noto Sans CJK SC`，否则中文会变方块。

## 演示动图怎么来的

`render_frames.py` 用 Agg 后端把动画逐帧导出成 PNG，再用 ffmpeg 合成 GIF：

```bash
python render_frames.py
ffmpeg -framerate 10 -i __frames_sf/f_%03d.png -vf "scale=560:-2" -loop 0 demo.gif
```
