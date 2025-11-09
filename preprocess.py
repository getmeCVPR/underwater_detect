# import cv2
#
# # 读取灰度图像
# image = cv2.imread(r"D:\dataset\preprocess\00001.bmp", cv2.IMREAD_GRAYSCALE)
#
# # 去噪
# denoised_image = cv2.fastNlMeansDenoising(image, None, 10, 7, 21)
#
# # 提高对比度
# clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
# enhanced_image = clahe.apply(denoised_image)
#
# # 边缘增强
# sharpened_image = cv2.addWeighted(enhanced_image, 1.5,
#                                    cv2.GaussianBlur(enhanced_image, (9, 9), 10), -0.5, 0)
#
# # 边缘检测
# edges = cv2.Canny(sharpened_image, 100, 200)
#
# # 保存结果
# cv2.imwrite(r"D:\dataset\preprocess\00001preprocessed_image.bmp", sharpened_image)
# cv2.imwrite(r"D:\dataset\preprocess\00001edges.bmp", edges)

# import cv2
# import numpy as np
#
# def piecewise_linear_transform(image, x_points, y_points):
#     """
#     对灰度图像进行分段线性灰度变换。
#
#     :param image: 输入灰度图像 (numpy 数组)
#     :param x_points: 原灰度分段点（列表或数组）
#     :param y_points: 目标灰度分段点（列表或数组）
#     :return: 经过分段线性变换后的图像
#     """
#     # 创建一个查找表，用于快速映射灰度值
#     lut = np.zeros(256, dtype=np.uint8)
#
#     # 遍历分段区间，计算每段的线性映射
#     for i in range(len(x_points) - 1):
#         x0, x1 = x_points[i], x_points[i + 1]
#         y0, y1 = y_points[i], y_points[i + 1]
#
#         # 避免除零错误，处理相等的 x 区间
#         if x1 == x0:
#             slope = 0
#         else:
#             slope = (y1 - y0) / (x1 - x0)
#
#         # 填充查找表
#         for x in range(x0, x1 + 1):
#             lut[x] = np.clip(y0 + slope * (x - x0), 0, 255)
#
#     # 应用查找表对图像进行变换
#     transformed_image = cv2.LUT(image, lut)
#
#     return transformed_image
#
#
# # 示例：加载灰度图并应用分段线性变换
# image = cv2.imread(r"D:\dataset\preprocess\before\00001.bmp", cv2.IMREAD_GRAYSCALE)
#
# # 定义分段点
# x_points = [0, 50, 100, 200, 255]   # 原灰度区间
# y_points = [0, 30, 180, 220, 255]  # 目标灰度区间
#
# # 进行分段线性灰度变换
# transformed_image = piecewise_linear_transform(image, x_points, y_points)
#
# # 保存结果
# cv2.imwrite(r"D:\dataset\preprocess\done\00001transformed_image.bmp", transformed_image)
#
# # 显示原图和结果
# cv2.imshow(r"D:\dataset\preprocess\done\00001Original", image)
# cv2.imshow(r"D:\dataset\preprocess\done\00001Transformed", transformed_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
#
# def piecewise_linear_transform(image, x_points, y_points):
#     # 创建查找表
#     lut = np.zeros(256, dtype=np.uint8)
#     for i in range(len(x_points) - 1):
#         x0, x1 = x_points[i], x_points[i + 1]
#         y0, y1 = y_points[i], y_points[i + 1]
#         if x1 != x0:
#             slope = (y1 - y0) / (x1 - x0)
#         else:
#             slope = 0
#         for x in range(x0, x1 + 1):
#             lut[x] = np.clip(y0 + slope * (x - x0), 0, 255)
#     return cv2.LUT(image, lut)
#
# # 读取灰度图像
# image = cv2.imread(r"D:\dataset\preprocess\before\00001.bmp", cv2.IMREAD_GRAYSCALE)
#
# # 调整灰度分段点
# x_points = [0, 50, 100, 200, 255]
# y_points = [50, 120, 200, 230, 255]
#
# # 分段线性灰度变换
# transformed_image = piecewise_linear_transform(image, x_points, y_points)
#
# # 对比度拉伸
# stretched_image = cv2.normalize(transformed_image, None, 0, 255, cv2.NORM_MINMAX)
#
# # 自适应直方图均衡化
# clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
# enhanced_image = clahe.apply(stretched_image)
#
# # 显示结果
# cv2.imshow(r"D:\dataset\preprocess\done\00001Original", image)
# cv2.imshow(r"D:\dataset\preprocess\done\00001Transformed", transformed_image)
# cv2.imshow(r"D:\dataset\preprocess\done\00001Enhanced", enhanced_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



# #############
# ##直方图均衡化
# ############
# import cv2
#
# # 读取 BMP 文件（确保是灰度图）
# image = cv2.imread(r"D:\dataset\preprocess\before\00003.bmp", cv2.IMREAD_GRAYSCALE)
#
# # 检查图像是否成功加载
# if image is None:
#     raise FileNotFoundError("The file 'gray_image.bmp' could not be found or opened.")
#
# # 对图像进行直方图均衡化
# equalized_image = cv2.equalizeHist(image)
#
# # 保存均衡化后的图像
# cv2.imwrite(r"D:\dataset\preprocess\done\00003equalized_image.bmp", equalized_image)
#
# # 显示原图和均衡化后的图像
# cv2.imshow("Original Image", image)
# cv2.imshow("Equalized Image", equalized_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()






##########################
####自适应直方图均衡化
##########################
# import cv2
# import numpy as np
#
# # 读取灰度图
# image = cv2.imread(r"D:\dataset\preprocess\before\test_00003.bmp", cv2.IMREAD_GRAYSCALE)
# ###test_00003.bmp
# # 创建 CLAHE 对象
# clahe = cv2.createCLAHE(clipLimit=10.0, tileGridSize=(8, 8))  # clipLimit 控制增强强度
#
# # 应用自适应直方图均衡化
# adaptive_equalized_image = clahe.apply(image)
#
# # 保存和显示结果
# cv2.imwrite(r"D:\dataset\preprocess\done\test_00003adaptive_equalized_image.bmp", adaptive_equalized_image)
# cv2.imshow("Original Image", image)
# cv2.imshow("Adaptive Equalized Image", adaptive_equalized_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# #################
# ##分段线性灰度变换
# #################
# import cv2
# import numpy as np
#
# def piecewise_linear_transform(image, x_points, y_points):
#     """
#     对图像进行分段线性灰度变换。
#
#     Args:
#         image (numpy.ndarray): 输入的灰度图像。
#         x_points (list): 输入灰度值的分段点。
#         y_points (list): 输出目标灰度值的分段点。
#
#     Returns:
#         numpy.ndarray: 变换后的灰度图像。
#     """
#     # 创建查找表（LUT）
#     lut = np.zeros(256, dtype=np.uint8)
#     for i in range(len(x_points) - 1):
#         x0, x1 = x_points[i], x_points[i + 1]
#         y0, y1 = y_points[i], y_points[i + 1]
#         if x1 != x0:
#             slope = (y1 - y0) / (x1 - x0)
#         else:
#             slope = 0
#         for x in range(x0, x1 + 1):
#             lut[x] = np.clip(y0 + slope * (x - x0), 0, 255)
#
#     # 应用查找表对图像进行变换
#     transformed_image = cv2.LUT(image, lut)
#     return transformed_image
#
# # 读取 BMP 图像
# image = cv2.imread(r"D:\dataset\preprocess\before\00003.bmp", cv2.IMREAD_GRAYSCALE)
#
# # 检查图像是否加载成功
# if image is None:
#     raise FileNotFoundError("The file 'test_00003.bmp' could not be found or opened.")
#
# # 定义分段点 (输入灰度值和对应的目标灰度值)
# x_points = [0, 50, 100, 150, 200, 255]
# y_points = [50, 120, 180, 200, 230, 255]
# # x_points = [0, 30, 70, 150, 200, 255]
# # y_points = [50, 100, 150, 180, 220, 255]
#
# # 应用分段线性灰度变换
# transformed_image = piecewise_linear_transform(image, x_points, y_points)
#
# # 保存增强后的图像
# cv2.imwrite(r"D:\dataset\preprocess\done\00003enhanced_image.bmp", transformed_image)
#
# # 显示原图和增强后的图像
# cv2.imshow("Original Image", image)
# cv2.imshow("Enhanced Image", transformed_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
# import matplotlib.pyplot as plt
#
# plt.plot(x_points, y_points, marker='o')
# plt.title("Piecewise Linear Transformation")
# plt.xlabel("Input Gray Level")
# plt.ylabel("Output Gray Level")
# plt.grid()
# plt.show()



import cv2
import numpy as np
import os
import matplotlib.pyplot as plt

def piecewise_linear_transform(image, x_points, y_points):
    """
    对图像进行分段线性灰度变换。

    Args:
        image (numpy.ndarray): 输入的灰度图像。
        x_points (list): 输入灰度值的分段点。
        y_points (list): 输出目标灰度值的分段点。

    Returns:
        numpy.ndarray: 变换后的灰度图像。
    """
    # 创建查找表（LUT）
    lut = np.zeros(256, dtype=np.uint8)
    for i in range(len(x_points) - 1):
        x0, x1 = x_points[i], x_points[i + 1]
        y0, y1 = y_points[i], y_points[i + 1]
        if x1 != x0:
            slope = (y1 - y0) / (x1 - x0)
        else:
            slope = 0
        for x in range(x0, x1 + 1):
            lut[x] = np.clip(y0 + slope * (x - x0), 0, 255)

    # 应用查找表对图像进行变换
    transformed_image = cv2.LUT(image, lut)
    return transformed_image

# 定义分段点 (输入灰度值和对应的目标灰度值)
x_points = [0, 50, 100, 150, 200, 255]
y_points = [50, 120, 180, 200, 230, 255]

# 输入文件夹和输出文件夹路径
input_folder = r"D:\dataset\UATD_light_cutclas\train\images"
output_folder = r"D:\dataset\UATD_light_cutclas\train\train0"

# 检查输出文件夹是否存在，若不存在则创建
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 遍历输入文件夹中的所有 BMP 文件
for filename in os.listdir(input_folder):
    if filename.endswith(".bmp"):
        # 读取 BMP 图像
        image_path = os.path.join(input_folder, filename)
        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        # 检查图像是否加载成功
        if image is None:
            print(f"Warning: The file {filename} could not be loaded.")
            continue

        # 应用分段线性灰度变换
        transformed_image = piecewise_linear_transform(image, x_points, y_points)

        # 保存增强后的图像
        output_path = os.path.join(output_folder, filename)
        cv2.imwrite(output_path, transformed_image)




