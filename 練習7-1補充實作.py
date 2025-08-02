import numpy as np
import cv2
import matplotlib.pyplot as plt
from matplotlib import rcParams

# 設定顯示中文與負號正常
rcParams['font.sans-serif'] = ['Microsoft JhengHei']
rcParams['axes.unicode_minus'] = False

# 讀取灰階圖片（自行換成你的圖片檔）
img = cv2.imread("kirby.jpg", cv2.IMREAD_GRAYSCALE)

# 定義常見濾波器
kernels = {
    "原圖": None,
    "模糊 (平均濾波)": np.ones((3, 3), np.float32) / 9,
    "銳利化": np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]]),
    "邊緣偵測 (Sobel X)": np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]),
    "邊緣偵測 (Sobel Y)": np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]]),
    "浮雕效果": np.array([[-2, -1, 0], [-1, 1, 1], [0, 1, 2]])
}

# 套用濾波器
results = {"原圖": img}
for name, kernel in kernels.items():
    if kernel is not None:
        results[name] = cv2.filter2D(img, -1, kernel)

# 顯示結果
plt.figure(figsize=(12, 8))
for i, (name, result) in enumerate(results.items()):
    plt.subplot(2, 3, i + 1)
    plt.imshow(result, cmap='gray')
    plt.title(name)
    plt.axis('off')
plt.tight_layout()
plt.show()
