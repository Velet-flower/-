"""把 starfield.py 逐帧渲染成图片，供 ffmpeg 合成 GIF。"""
import matplotlib
matplotlib.use("Agg")
import warnings, os, sys
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import starfield as S   # 导入即建好 fig / ax / stars（Agg 下 show() 自动返回）

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "__frames_sf")
os.makedirs(OUT, exist_ok=True)

N = 90
for i in range(N):
    S.animate(i)
    S.fig.savefig(os.path.join(OUT, f"f_{i:03d}.png"), dpi=150, facecolor=S.fig.get_facecolor())
print("frames", N, "->", OUT)
