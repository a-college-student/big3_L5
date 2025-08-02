import numpy as np
import cv2

img1 = cv2.imread("me.jpg", 0)
img2 = cv2.equalizeHist(img1)
'''
✅ 這是關鍵！

cv2.equalizeHist(...) 是 OpenCV 內建的直方圖等化函式

傳入原圖 img1，會回傳一張「對比加強」後的新圖 img2

❗注意：這只能用在灰階影像，如果圖片是彩色，要先轉灰階才行！


'''


cv2.imshow("Original Image", img1)
cv2.imshow("Histogram Equalization", img2)

cv2.waitKey(0)
