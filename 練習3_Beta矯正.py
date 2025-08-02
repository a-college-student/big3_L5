
import numpy as np
import cv2
import scipy.special as special  
#scipy.special：數學特殊函數，這裡用 special.betainc() → 不完全 Beta 函數

def beta_correction(f, a=2.0, b=2.0):

    g = f.copy()  # 複製影像以免修改原圖
    nr, nc = f.shape[:2]  # 取得影像的高度與寬度

    # 建立 0~1 的 256 個取樣點 (對應像素值的正規化)
    x = np.linspace(0, 1, 256)
    '''
    np.linspace(start, stop, num) 函式介紹:
    這是 NumPy 提供的一個產生等間距數列的函式，會回傳一個陣列。
    語法:
    np.linspace(起始值, 結束值, 要產生幾個數)
    
    範例:
    x = np.linspace(0, 1, 5)
    print(x)
    結果:[0.   0.25  0.5  0.75  1.  ]
    意思是從 0 到 1，平均切成 5 個點（含頭含尾）。


    因為影像的每個像素強度是 255（整數），
    但要丟進 Beta 函數 裡面，它要求輸入的範圍是 0~1 中的小數，
    所以要先「正規化」成 [0, 1] 的形式來查表。
    
    所以這裡是從0~1中間等間距取256個數

    '''
    # 查表：用 Beta 函數計算每個像素對應的新值（0~255）
    table = np.round(special.betainc(a, b, x) * 255, 0) #為何不需用for迴圈給每個位置賦值見影像對比說明
    '''
    scipy.special.betainc(a, b, x)
    不完全貝他函數的正規化版（regularized incomplete beta function）
    使用方法:
    a 和 b：控制貝他函數形狀（也就是對比度）
    x：輸入資料（必須在 0~1 範圍內，可以是一個數、list 或 NumPy 陣列）在這裡是NumPy 陣列

    y：回傳一樣大小的陣列，值也在 0~1


    
    '''



    '''
    | 部分程式碼                  | 作用說明                                      
    | -------------------------- | ----------------------------------------- 
    | `special.betainc(a, b, x)` | 計算 **不完全 Beta 函數值**，輸入為 x（0~1），輸出也是 0~1 
    | `* 255`                    | 將結果從 0~1 轉回 0~255 的像素範圍               
    | `np.round(..., 0)`         | 四捨五入，保留整數                                 
    | `table = ...`              | 將 256 個查表結果儲存成陣列，方便後續查表                   

    '''

    # 如果是灰階圖
    if f.ndim != 3:
        for x in range(nr):
            for y in range(nc):
                g[x, y] = table[f[x, y]]
    # 彩色圖：每個通道都要做一次
    else:
        for x in range(nr):
            for y in range(nc):
                for k in range(3):  # R, G, B
                    g[x, y, k] = table[f[x, y, k]]

    return g

def main():
    img = cv2.imread("kirby.bmp", -1)  # 用灰階方式讀圖

    img1 = beta_correction(img, a=0.01, b=0.01)  # 對比降低
    img2 = beta_correction(img, a=10.0, b=10.0)  # 對比提高

    cv2.imshow("Original Image", img)
    cv2.imshow("Beta Correction (a = b = 0.5)", img1)
    cv2.imshow("Beta Correction (a = b = 2.0)", img2)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

main()
