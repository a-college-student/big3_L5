# convolution2D.py
#只要用到捲積運算，都會上下左右翻轉濾波器
'''
捲積相關函式:
| 函式                        | 套件    | 是否會自動翻轉濾波器？ 
| --------------------------- | ------- | ----------- 
| `scipy.signal.convolve2d()` | SciPy   | ✅ 會翻轉       
| `cv2.filter2D()`            | OpenCV  | ✅ 會翻轉       




'''
'''
如果想要自訂濾波器，不想要翻轉，可以用下列函式

| 函式                         | 是否不翻轉濾波器？                    
| ---------------------------- | ---------------------------- 
| `scipy.signal.correlate2d()` | ✅ 不翻轉                        
| `cv2.matchTemplate()`        | ✅ 不翻轉                        
| `tensorflow.nn.conv2d()`     | ✅ 不翻轉（其實是 cross-correlation） 




'''

import numpy as np
from scipy.signal import convolve2d

x = np.array( [[1, 1, 1], [1, 1, 1], [1, 1, 1]] )
h = np.array( [[1, 2, 3], [4, 5, 6], [7, 8, 9]] )

y = convolve2d(x, h, 'same')

print("x =")
print(x)
print("h =")
print(h)
print("Convolution y =")
print(y)


'''
補充:雖然捲積的定義是要上下左右翻轉濾波器

那為什麼現在很多地方說「卷積」卻不翻轉？
這是因為：

✅ 深度學習框架（如 TensorFlow、PyTorch）其實做的是 Cross-Correlation（互相關）
他們沒有翻轉濾波器

但還是叫 Conv2D（習慣上的命名）

所以嚴格來說，它們實作的是「不翻轉的卷積」，正確名稱應該是 Cross-Correlation，
但為了方便或沿用術語，還是叫做「卷積」。


重點筆記:

| 名稱              | 是否翻轉  | 實際用途                    
| ----------------- | -----     | ----------------------- 
| Convolution       | ✅ 翻轉  |   影像處理、數學、信號處理          
| Cross-Correlation | ❌ 不翻轉 | CNN（深度學習）、TensorFlow 預設 

'''
 