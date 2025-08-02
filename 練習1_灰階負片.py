# 匯入 numpy，讓我們可以對圖片進行數學運算（例如每個像素取反）
import numpy as np

# 匯入 OpenCV，用來讀取和顯示影像
import cv2

# 定義一個函式：輸入原始影像 f，輸出負片影像 g
def image_negative(f):
    g = 255 - f  # 每個像素都做反轉，亮的變暗，暗的變亮
    return g     # 回傳負片影像

# 主程式開始
def main():
    # 讀取圖檔 "Lenna.bmp"，-1 表示保留原圖格式（彩色、透明度都保留）
    img1 = cv2.imread("image.jpg", 0)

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
