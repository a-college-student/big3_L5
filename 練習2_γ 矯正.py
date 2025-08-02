import numpy as np
import cv2

def gamma_correction(f, gamma=2.0):
    g = f.copy()
    nr, nc = f.shape[:2]
    c = 255.0 / (255.0 ** gamma)
    #c的寫法可以看2-1說明和圖片

    table = np.zeros(256)
    '''
    使用查表法比動態計算來的快，因為每一張圖有成千上萬個像素，先把0~255像素對應到的新像素
    放進表格，到時候就不需要重新計算，只需要查表就好了。
    '''

    for i in range(256):
        table[i] = round((i ** gamma) * c, 0)

        '''
        這段for迴圈是計算每一個像素值經過轉換後會是甚麼值先放進陣列中方便之後查表
        把0~255的強度值都先經過伽瑪（gamma）轉換然後存放進陣列
        '''

    if f.ndim != 3:  # 灰階圖
        for x in range(nr):
            for y in range(nc):
                g[x, y] = table[f[x, y]]
                '''
                如果是灰階圖直接將f[x, y]原本的強度套進去，看看經果轉換後是強度多少
                
                '''
    else:  # 彩色圖
        for x in range(nr):
            for y in range(nc):
                for k in range(3):  # R、G、B 通道
                    g[x, y, k] = table[f[x, y, k]]
                    '''
                    如果是彩色圖，就需要堆三個通道都進行查表替換
                    '''

    return g

def main():
    img = cv2.imread("kirby.bmp", -1)  
    img1 = gamma_correction(img, 0.1)
    img2 = gamma_correction(img, 10)
    img3 = gamma_correction(img, 2)

    cv2.imshow("Original Image", img)
    cv2.imshow("Gamma = 0.1", img1)
    cv2.imshow("Gamma = 0.2", img2)
    cv2.imshow("Gamma = 0.5", img3)

    cv2.waitKey(0)

main()
