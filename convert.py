import os
import xml.etree.ElementTree as ET

# 我們定義的分類邏輯 (自動判斷資源回收或一般垃圾)
# 只要 XML 標籤裡有這些單字，就歸類為「資源回收 (0)」，否則是「一般垃圾 (1)」
recycle_keywords = ['plastic', 'bottle', 'can', 'metal', 'glass', 'paper', 'box']

def convert_box(size, box):
    # 將 XML 的邊界座標，轉換成 YOLO 需要的「中心點與長寬比例」
    dw = 1. / size[0]
    dh = 1. / size[1]
    x = (box[0] + box[1]) / 2.0
    y = (box[2] + box[3]) / 2.0
    w = box[1] - box[0]
    h = box[3] - box[2]
    return (x * dw, y * dh, w * dw, h * dh)

def convert_annotation(xml_file):
    try:
        tree = ET.parse(xml_file)
        root = tree.getroot()
        size = root.find('size')
        w = int(size.find('width').text)
        h = int(size.find('height').text)

        txt_file = xml_file.replace('.xml', '.txt')
        with open(txt_file, 'w') as out_file:
            for obj in root.iter('object'):
                # 取得標註的垃圾名稱
                cls_name = obj.find('name').text.lower()
                
                # 判斷類別
                class_id = 1 # 預設為一般垃圾 (General Waste)
                for kw in recycle_keywords:
                    if kw in cls_name:
                        class_id = 0 # 資源回收 (Recycle)
                        break
                        
                xmlbox = obj.find('bndbox')
                b = (float(xmlbox.find('xmin').text), float(xmlbox.find('xmax').text),
                     float(xmlbox.find('ymin').text), float(xmlbox.find('ymax').text))
                bb = convert_box((w, h), b)
                
                # 寫入 txt 檔案
                out_file.write(f"{class_id} {' '.join(map(str, bb))}\n")
        return True
    except Exception as e:
        print(f"轉換 {xml_file} 時發生錯誤: {e}")
        return False

print("=========================================")
print("  啟動資料轉換魔法：XML 轉 YOLO TXT")
print("=========================================")

# 針對 train 和 val 資料夾進行轉換
folders = ['labels/train', 'labels/val']
count = 0

for folder in folders:
    if not os.path.exists(folder):
        print(f"找不到資料夾 {folder}，請確認你有按照上一部的指示建立！")
        continue
        
    for filename in os.listdir(folder):
        if filename.endswith('.xml'):
            xml_path = os.path.join(folder, filename)
            if convert_annotation(xml_path):
                os.remove(xml_path) # 轉換成功後，把沒用的 xml 刪掉
                count += 1

print(f"✅ 轉換完成！共成功轉換 {count} 個檔案。")
print("現在你的 labels 資料夾裡應該全都是 YOLO 看得懂的 .txt 檔了！")