from ultralytics import YOLO
# 加载训练好的模型或者网络结构配置文件
model = YOLO(r'D:\codes\yolov11\ultralytics-main\runs\detect\train\weights\best.pt')
# model = YOLO('ultralytics/cfg/models/v8/yolov8n.yaml')
print(model.info(detailed=True))
