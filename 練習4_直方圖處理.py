import numpy as np
import cv2
import matplotlib.pyplot as plt
from matplotlib import rcParams  
#從 matplotlib 套件中，載入一個專門控制圖表樣式的設定字典，叫做 rcParams，為了顯示中文

#設定支援中文字型（Windows 常見字體）
rcParams['font.sans-serif'] = ['Microsoft JhengHei']# 微軟正黑體
#把原本預設用來顯示英文的字型，換成能顯示中文的字型。


def histogram(f):
    if f.ndim != 3:  # 灰階影像
        hist = cv2.calcHist([f], [0], None, [256], [0, 256])
        '''
        語法介紹:hist = cv2.calcHist(images, channels, mask, histSize, ranges)
        | 參數        | 意思                                   
        | ---------- | ------------------------------------ 
        | `images`   | 傳入的圖片（用中括號包起來，例如 `[img]`）   

        | `channels` | 要統計第幾個通道（0是灰階或藍，1是綠，2是紅）      

        | `mask`     | 要不要只計算一部分圖（通常寫 `None` 表示整張圖）   

        | `histSize` | 要分成幾個區間（通常寫 `[256]`，表示 0~255 每個值都統計） 
        
        | `ranges`   | 強度範圍（通常寫 `[0, 256]`，表示從 0 到 255）     

        
        '''
        plt.plot(hist, color='k')
        '''
        plt.plot()介紹:
        是 matplotlib.pyplot 中用來畫線圖（折線圖）的函式，也就是把一組數據畫成「點連成的線」
        最簡單的用法：
        import matplotlib.pyplot as plt

        y = [1, 3, 2, 5, 4]
        plt.plot(y)
        plt.show()
        這會畫出這 5 個點：
        (0,1), (1,3), (2,2), (3,5), (4,4)，x軸自動是索引值 [0, 1, 2, 3, 4]，y軸是你給的數字。



        -------------------------

        plt.plot(hist) 相當於幫你做了：
        x = [0, 1, 2, 3, ..., 255]   # 當作 X 軸（亮度）
        y = hist                     # Y 軸是每個亮度出現的次數
        plt.plot(x, y)               # 幫你畫出折線圖

        所以plt.plot(hist, color='k')就是輸出會自動幫我x軸用索引值，y用對應值，後做出折線圖



        
        
        '''
    else:  # 彩色影像
        color = ('b', 'g', 'r')
        for i, col in enumerate(color):
            hist = cv2.calcHist([f], [i], None, [256], [0, 256])
            '''
        語法介紹:hist = cv2.calcHist(images, channels, mask, histSize, ranges)
        | 參數        | 意思                                   
        | ---------- | ------------------------------------ 
        | `images`   | 傳入的圖片（用中括號包起來，例如 `[img]`）   

        | `channels` | 要統計第幾個通道（0是灰階或藍，1是綠，2是紅）      

        | `mask`     | 要不要只計算一部分圖（通常寫 `None` 表示整張圖）   

        | `histSize` | 要分成幾個區間（通常寫 `[256]`，表示 0~255 每個值都統計） 
        
        | `ranges`   | 強度範圍（通常寫 `[0, 256]`，表示從 0 到 255）     

        
        '''
            plt.plot(hist, color=col)

            '''
            plt.plot(hist, color=col)重複三次不會畫三個圖，因為第一次執行時，
            plt.plot(...)看到你沒有畫布，會自動開一張，接下來執行plt.plot(...)
            都會畫在同一張圖上

            流程圖:
            plt.plot(...)   # 沒有畫布？幫你自動開一張！
            plt.plot(...)   # 繼續畫在同一張
            plt.show()      # 顯示這張圖

            '''
    
    plt.xlim([0, 256])
    '''
    因為Matplotlib 會根據你資料的範圍 自動決定 X 軸的起訖值，如果剛好某個強度沒值，他可能會跳過。
    例如沒有250以上，他就只顯示x軸到250

    所以就算資料中沒有某些亮度（例如：完全沒有亮度 250 的像素），我們也希望 X 軸完整顯示整個範圍，才不會誤導讀者。
    '''

    plt.xlabel("強度")       # ✅ 中文 X 軸標籤
    plt.ylabel("像素數量")   # ✅ 中文 Y 軸標籤
    plt.title("直方圖")      # ✅ 中文標題
    plt.grid(True)          #顯示格線，可有可無
    
    plt.show()

def main():
    img = cv2.imread("image.jpg", -1)

    cv2.imshow("原始影像", img)
    histogram(img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

main()
