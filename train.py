from ultralytics import YOLO

# 1. 載入 YOLOv8 最小型的預訓練模型 (Nano版本，訓練最快)
model = YOLO('yolov8n.pt') 

# 2. 開始訓練！餵入你的 data.yaml，設定訓練 10 輪 (epochs)
model.train(data='data.yaml', epochs=10, imgsz=640)