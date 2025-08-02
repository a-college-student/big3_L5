import numpy as np
import cv2

img1 = cv2.imread("kirby.jpg", -1)
img2 = cv2.blur(img1, (5, 5))
'''
cv2.blur() 是 OpenCV 中的平均濾波函式

使用方法:
安裝好 OpenCV：輸入以下指令安裝:pip install opencv-python
cv2.blur(img1, (5, 5)) 對圖做 5x5 平均律波處理

圖做 5x5 平均律波處理意思:
對每個像素，用它「周圍 5x5 的像素值平均起來」，再當作新的像素值。

就像你把某點附近的 25 個點都加總平均，然後用這個平均值來取代原來的點，
這樣會讓圖像變得比較「模糊、柔和」。


'''

cv2.imshow("Original Image", img1)
cv2.imshow("Average Filtering", img2)
cv2.waitKey(0) 