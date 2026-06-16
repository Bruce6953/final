from ultralytics import YOLO
import cv2

# 1. 讀取你剛剛訓練好的專屬模型
model = YOLO('runs/detect/train-2/weights/best.pt')

# 2. 讓模型去辨識你的靜態照片 test.jpg
# save=True 會自動幫你把畫好框框的結果存成新圖片！
results = model('test.jpg', show=True, save=True)

# 顯示畫面等待你按任意鍵關閉
cv2.waitKey(0)
cv2.destroyAllWindows()