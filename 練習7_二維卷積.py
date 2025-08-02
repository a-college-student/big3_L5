import numpy as np
from scipy.signal import convolve2d  # ✅ 匯入 2D 卷積函式

x = np.array( [[1, 1, 1], 
               [1, 1, 1], 
               [1, 1, 1]] )  # ✅ 3x3 的輸入圖像 (image)

h = np.array( [[1, 2, 3], 
               [4, 5, 6], 
               [7, 8, 9]] )  # ✅ 3x3 的濾波器 (kernel)

y = convolve2d( x, h, 'same' )      # ✅ 執行「same 模式」的卷積

print("x =")
print(x)
print("h =")
print(h)
print("Convolution y =")
print(y)
