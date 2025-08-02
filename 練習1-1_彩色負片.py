import numpy as np
import cv2

# 定義一個函式：輸入原始影像 f，輸出負片影像 g
def image_negative(f):
    g = 255 - f  # 每個像素都做反轉，亮的變暗，暗的變亮
    return g     # 回傳負片影像

'''
g = 255 - f 解釋:
在numpy裡面支援這樣的向量減法

NumPy 的運算（像 255 - f）會自動對整張圖每個像素、每個通道同時套用運算，所以：

灰階圖：每個像素做 255 - 灰階值

彩色圖：每個像素的 R、G、B 通道都各自做 255 - 值

這種寫法叫做 向量化運算（vectorized operation）
'''

# 主程式開始
def main():
    # 讀取圖檔 "Lenna.bmp"，-1 表示保留原圖格式（彩色、透明度都保留）
    img1 = cv2.imread("br.jpg", -1)

    # 呼叫負片函式，處理影像
    img2 = image_negative(img1)

    # 顯示原始影像
    cv2.imshow("Original Image", img1)

    # 顯示負片影像
    cv2.imshow("Image Negative", img2)

    # 等待使用者按鍵後關閉視窗
    cv2.waitKey(0)
    cv2.destroyAllWindows()  # 關閉所有 OpenCV 視窗

# 呼叫主程式
main()

