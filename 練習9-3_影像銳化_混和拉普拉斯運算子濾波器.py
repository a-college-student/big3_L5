import numpy as np
import cv2

def composite_laplacian(f):
    # 自訂銳化用的 Laplacian 卷積核
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])
                       
    '''
    [0  -1   0]
    [-1  5  -1]
    [0  -1   0]
    這個卷積核可以拆解成：5 × 中心像素 －（周圍四個像素各 1 倍）
    換句話說：讓中心像素比周圍更突出
    
    ✅ 2. 為什麼這樣會銳化？
    如果中心和周圍差不多（平坦區域）：
    5×中心 - 周圍 ≈ 中心不會變化太多
    
    如果中心跟周圍差很多（邊緣）：
    中心亮 → 變得更亮
    中心暗 → 變得更暗
    
    👉 邊緣的亮暗差距被放大 → 看起來更清楚
    
    ✅ 舉例:假設一塊影像像素是這樣:周圍: 100，中心: 150
    銳化後中心 = 5*150 - (100+100+100+100)
               = 750 - 400
               = 350 → clip 後變 255（非常亮）
               
    ✅ 結果：邊緣亮的地方會更亮，暗的地方會更暗 → 銳化效果           



    
    '''

    # 用 filter2D 做卷積運算（CV_32F 可保留正負值與精度）
    temp = cv2.filter2D(f, cv2.CV_32F, kernel)

    # clip 限制在 0~255，避免溢位，並轉成 uint8 以便顯示
    g = np.uint8(np.clip(temp, 0, 255))

    return g

def main():
    img1 = cv2.imread("image.jpg", -1)   # 讀取原圖（灰階或彩色）
    img2 = composite_laplacian(img1)     # 做銳化處理

    cv2.imshow("Original Image", img1)   # 顯示原圖
    cv2.imshow("Composite Laplacian", img2)  # 顯示銳化後的圖
    cv2.waitKey(0)                       # 等待按鍵結束

main() 