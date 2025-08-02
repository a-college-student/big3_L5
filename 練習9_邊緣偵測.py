import numpy as np       # 匯入 NumPy，用來處理矩陣
import cv2               # 匯入 OpenCV，做影像處理

# 定義 Sobel 邊緣偵測函式
def Sobel_gradient(f, direction=1):
    '''
    這行是定義一個函式 Sobel_gradient，它接收兩個參數：
    f 是你輸入的圖片
    direction 是你想要算哪個方向的梯度（1: x、2: y、其他: 合併）
    
    '''
    sobel_x = np.array([[-1, -2, -1],
                        [ 0,  0,  0],
                        [ 1,  2,  1]])
    #這是 x 方向的 Sobel 核，用來偵測 上下亮度差 → 找出 水平邊緣
    
    sobel_y = np.array([[-1,  0,  1],
                        [-2,  0,  2],
                        [-1,  0,  1]])

    # 這是 y 方向的 Sobel 核，用來偵測 左右亮度差 → 找出 垂直邊緣

    if direction == 1:
        grad_x = cv2.filter2D(f, cv2.CV_32F, sobel_x)
        '''
        cv2.filter2D：對圖片做捲積，使用 sobel_x 核
        cv2.CV_32F：讓計算結果有浮點數精度（避免資料溢位）
        
        cv2.CV_32F介紹:用 32 位元浮點數來存計算結果(包括正負)
        
        不用原本的8-bit（uint8）而用 cv2.CV_32F的原因:
        
        因為在做邊緣偵測（像 Sobel）時，有可能會出現：
        負數（例如：亮度變化是從白變黑）
        超過 255 的數字（例如：邊緣變化太強）
        如果你用一般的 8-bit（uint8），只能存：0到255
        沒辦法存負數 → 結果會錯！
        
        所以用 CV_32F（float 32位）可以：
        | 特點       | 好處       
        | -----      | -------- 
        | 可以存負數 | 邊緣變化方向正確 
        | 可以存小數 | 更精準      
        | 不會溢位   | 安全       

        補充_甚麼是（uint8）:
        | 名稱    | 意思                      
        | ------- | ---------------------- 
        | `uint8` | Unsigned（無號）+ 8-bit 
        |         | 就是只能存 0 ~ 255 的整數  
        
        ❌ 如果用 uint8 做 Sobel，會怎樣？
        在做邊緣偵測時，像素值常會變成負的，比如：
        左邊亮（255），右邊暗（0）
        做差會變成：0 - 255 = -255
        但是 uint8 沒辦法存負數，會： 
        
        變成錯誤數值
        被截斷成亂碼
        或是變成 0（完全消失）
        
        這會讓你抓不到正確的邊緣！

        
        '''
        gx = abs(grad_x) # 取絕對值，不管邊緣方向，只看強度
        #要先gx = abs(grad_x)，不然np.clip會遺失負的強度變化
        
        g = np.uint8(np.clip(gx, 0, 255))  # 限制範圍到 0~255 並轉換成 uint8 格式
        '''
        np.clip補充:
        假設你有個數值陣列：result = np.array([-200, -50, 0, 100, 260], dtype=np.float32)
        np.clip(result, 0, 255)
        這一步會把數值「夾住」在 0 到 255 之間：clipped = [0, 0, 0, 100, 255]
        負數會直接用0取代，所以為了保留強度，才需要先取絕對值
        
        
        '''

    elif direction == 2:
        grad_y = cv2.filter2D(f, cv2.CV_32F, sobel_y)
        gy = abs(grad_y)
        g = np.uint8(np.clip(gy, 0, 255))

    # 其他情況：合併 x 與 y 方向梯度
    else:
        grad_x = cv2.filter2D(f, cv2.CV_32F, sobel_x)
        grad_y = cv2.filter2D(f, cv2.CV_32F, sobel_y)
        magnitude = abs(grad_x) + abs(grad_y)
        g = np.uint8(np.clip(magnitude, 0, 255))

    return g  # 回傳邊緣圖像

# 主程式
def main():
    img = cv2.imread("kirby.bmp", 0)  # 讀取圖片，保留原始格式（彩色或灰階）

    gx = Sobel_gradient(img, 1)        # x 方向邊緣
    gy = Sobel_gradient(img, 2)        # y 方向邊緣
    g  = Sobel_gradient(img, 3)        # 合併邊緣

    # 顯示影像視窗
    cv2.imshow("Original Image", img)
    cv2.imshow("Gradient in x", gx)
    cv2.imshow("Gradient in y", gy)
    cv2.imshow("Gradient", g)
    cv2.waitKey(0)                     # 等待任意鍵結束

main()  # 執行主程式 

'''
🎯 Gx vs Gy 是什麼？
它們是圖片亮度變化的方向性偵測器。
| 名稱   | 偵測什麼方向的變化？       | 對應到圖片中的邊緣形狀  |
| ---- | ---------------- | ------------ |
| `Gx` | **左右亮度變化**（x 方向） | **垂直邊緣**（直的） |
| `Gy` | **上下亮度變化**（y 方向） | **水平邊緣**（橫的） |

'''