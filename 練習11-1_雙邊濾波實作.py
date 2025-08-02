import numpy as np
import cv2

# 讀取圖片
img1 = cv2.imread("image.jpg", 1)

# 雙邊濾波處理
# 參數: (原圖, d=5, sigmaColor=50, sigmaSpace=50)
img2 = cv2.bilateralFilter(img1, 5, 1000, 1000)
'''  
參數快速說明
5 → 鄰域直徑 (d)，像素距離的範圍

50 (sigmaColor) → 顏色相似度，數值大 = 不管顏色差多大都會被平滑（更模糊）

50 (sigmaSpace) → 空間距離影響，數值大 = 更遠的像素也會參與（更模糊）

'''

# 顯示原圖與濾波後圖像
cv2.imshow("Original Image", img1)
cv2.imshow("Bilateral Filtering", img2)

cv2.waitKey(0)

'''
✅ 1. 函式格式 : cv2.bilateralFilter(src, d, sigmaColor, sigmaSpace)
✅ 2. 參數說明
(1) src → 原始影像
你要處理的圖片，可以是灰階或彩色。

(2) d → 局部區域的直徑 (Diameter)
決定要考慮多大範圍的像素

例如：
d=5 → 只看距離中心 5 像素以內的點
d 大 → 參與計算的像素更多 → 更模糊
通常設小一點（3~9），因為雙邊濾波重點不是靠 d，而是靠下面兩個 sigma。

(3) sigmaColor → 顏色相似度
值大 → 顏色差異大的像素也會被混合 → 模糊強
值小 → 只有顏色很接近的像素才會互相平滑 → 邊緣保留更好

✔ 簡單說：
小 sigmaColor → 邊緣保留清楚
大 sigmaColor → 更像高斯模糊，容易糊邊

(4) sigmaSpace → 空間距離影響
控制距離遠近的權重

值大 → 即使很遠的像素也會參與 → 整體更模糊
值小 → 只考慮附近像素 → 去雜訊範圍小

✅ 3. 特殊效果
「sigmaColor ≈ sigmaSpace，且兩個值都設大」 → 圖像會變成「卡通化 (Cartoonish)」效果
因為大範圍內的顏色會被大幅平滑，但邊緣仍清楚。

✅ 4. 總結一句話
d 控制範圍大小，sigmaColor 控制顏色混合程度，sigmaSpace 控制距離影響。
合理搭配 → 可以去雜訊、保邊緣；值設太大 → 變卡通化。


'''

'''

卡通化 (Cartoonish)」的意思就是：圖像看起來像卡通畫一樣，顏色平滑乾淨，但邊緣還是很清楚。

'''
 