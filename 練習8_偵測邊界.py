import numpy as np       # 匯入 NumPy，用來處理矩陣
import cv2               # 匯入 OpenCV，做影像處理

# 定義 Sobel 邊緣偵測函式
def Sobel_gradient(f, direction=1):
    # 定義 Sobel X 與 Y 的卷積核
    sobel_x = np.array([[-1, -2, -1],
                        [ 0,  0,  0],
                        [ 1,  2,  1]])
    
    sobel_y = np.array([[-1,  0,  1],
                        [-2,  0,  2],
                        [-1,  0,  1]])

    # direction = 1：只算 x 方向梯度
    if direction == 1:
        grad_x = cv2.filter2D(f, cv2.CV_32F, sobel_x)
        gx = abs(grad_x)
        g = np.uint8(np.clip(gx, 0, 255))  # 限制範圍到 0~255 並轉換成 uint8 格式

    # direction = 2：只算 y 方向梯度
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
    img = cv2.imread("image.jpg", -1)  # 讀取圖片，保留原始格式（彩色或灰階）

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
 