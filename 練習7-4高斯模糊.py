# gaussian_filtering.py
import numpy as np
import cv2

img1 = cv2.imread("kirby.jpg", -1)
img2 = cv2.GaussianBlur(img1, (5, 5), 0)

'''
cv2.GaussianBlur()介紹:

這是OpenCV裡的高斯模糊濾波器函式
它的作用是：
用高斯函數（鐘形曲線）對影像進行模糊處理，
比「平均模糊」更自然，效果更柔順，可用於去除雜訊或做特效處理

使用語法:cv2.GaussianBlur(src, ksize, sigmaX[, dst[, sigmaY[, borderType]]])

| 參數         | 說明                           
| ------------ | ---------------------------- 
| `src`        | 原始影像（圖片）                     
| `ksize`      | 濾波器大小（例如 `(5, 5)` 表示 5x5 區域） 
| `sigmaX`     | X 方向的高斯函數標準差（設定為 0 時會自動推算）   
| `sigmaY`     | Y 方向的標準差（可省略，省略時 = sigmaX）   
| `borderType` | 邊界處理方式（預設就好，通常不用改）           



'''
'''
補充說明：為什麼要用高斯模糊？
因為高斯權重是中心大、旁邊小（像鐘形曲線）：

中心像素比較重要

周圍像素影響較小

所以模糊效果更自然，不會有硬邊或明顯失真
'''


cv2.imshow("Original Image", img1)
cv2.imshow("Gaussian Filtering", img2)
cv2.waitKey(0)
 