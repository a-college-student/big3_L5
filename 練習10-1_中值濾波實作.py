import cv2
import numpy as np

# === 1. 加入鹽與胡椒雜訊的函式 ===
def add_salt_pepper_noise(image, salt_prob=0.01, pepper_prob=0.01):
    '''
    salt_prob=0.01 → 鹽（白點）的比例 = 1% 的像素會變白 (255)
    pepper_prob=0.01 → 胡椒（黑點）的比例 = 1% 的像素會變黑 (0)
    
    '''
    noisy = image.copy()
    rows, cols = noisy.shape[:2]

    # 加鹽（白點）
    num_salt = int(salt_prob * rows * cols)
    for _ in range(num_salt):
        x = np.random.randint(0, rows)
        #np.random.randint → 隨機生成像素座標
        '''
        np.random.randint(0, rows) 的意思是：在 0 ~ rows-1 之間，隨機生成一個整數。
        
        '''
        y = np.random.randint(0, cols)
        noisy[x, y] = 255

    # 加胡椒（黑點）
    num_pepper = int(pepper_prob * rows * cols)
    for _ in range(num_pepper):
        x = np.random.randint(0, rows)
        y = np.random.randint(0, cols)
        noisy[x, y] = 0

    return noisy

# === 2. 中值濾波處理 ===
def median_filter(image, ksize=3):
    return cv2.medianBlur(image, ksize)
    '''
    文法介紹:
    cv2.medianBlur(src, ksize)
    | 參數     | 意思                          
    | ---------| --------------------------- 
    | `src`    | 輸入的圖片（可以是灰階或彩色）             
    | `ksize`  | 濾波的「視窗大小」，必須是奇數（3、5、7…） 


    
    
    '''

# === 3. 主程式 ===
def main():
    # 讀取灰階圖片
    img = cv2.imread("kirby.bmp", 0)  # 0 表示灰階

    # 加入鹽胡椒雜訊
    noisy_img = add_salt_pepper_noise(img, 0.02, 0.02)

    # 使用中值濾波去除雜訊
    denoised_img = median_filter(noisy_img, 3)

    # 顯示結果
    cv2.imshow("Original", img)
    cv2.imshow("Noisy (Salt & Pepper)", noisy_img)
    cv2.imshow("Denoised (Median Filter)", denoised_img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

main()
 