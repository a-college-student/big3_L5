import numpy as np

# 輸入訊號 x
x = np.array([1, 2, 4, 3, 2, 1, 1])

# 濾波器 h（也稱為 kernel）
h = np.array([1, 2, 3, 1, 1])

# 完整卷積（長度 = len(x) + len(h) - 1）
y = np.convolve(x, h, 'full')

# 相同長度卷積（長度 = len(x)）
y1 = np.convolve(x, h, 'same')

# 輸出結果
print("x =", x)
print("h =", h)
print("Full Convolution y =", y)
print("Same Convolution y1 =", y1)
