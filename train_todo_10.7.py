# import ultralytics
# from ultralytics import YOLO
#
# # 加载 YOLOv8 模型
# model = YOLO("yolo11MLCA.yaml")  # 使用预训练的 YOLO11s 模型
#
# # 指定数据集文件路径
# data_path = 'sensor.yaml'  # 替换为你的 data.yaml 文件路径
#
# # 训练模型
# model.train(data=data_path, epochs=50, device= 'cpu' , imgsz=640, batch=16)  # 根据需要调整参数
#
# # 打印库版本
# print(ultralytics.__version__)


import ultralytics
from ultralytics import YOLO

# 建议添加一个main作为程序入口，可以避免某些多线程报错
if __name__ == '__main__':
    ## 加载模型（三选一）
    # # 1.使用配置文件构建模型
    # model = YOLO("yolov8n.yaml")  # build a new model from scratch
    # # 2.使用预训练模型构建
    # model = YOLO("yolov8n.pt")  # load a pretrained model (recommended for training)
    # 3.使用预训练模型
    model = YOLO('yolov10n_lightneck.yaml').load('yolov10n.pt')  # 从配置构建并传递权重#

    ## 使用模型

    # 训练,可以传入的传参参考ultralytics/cfg/default.yaml里面的Train settings部分
    model.train(data="cut_sensor.yaml", epochs=50, device='cpu', imgsz=640, batch=16)  # train the model

    # 打印库版本
    print(ultralytics.__version__)

    # # 评估
    # metrics = model.val()  # evaluate model performance on the validation set
    #
    # # 推理，可以传入的传参参考ultralytics/cfg/default.yaml里面的Prediction settings部分
    # results = model("https://ultralytics.com/images/bus.jpg")  # predict on an image
    # # 导出onnx格式模型文件
    # path = model.export(format="onnx")  # export the model to ONNX format

