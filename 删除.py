# import os
# import shutil
#
# # 定义需要保留的类别，并为新类别创建ID映射
# original_classes = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]  # 原始类别ID
# retained_classes = [3, 4, 5, 6, 7, 9]  # 需要保留的类别ID
#
# # 创建新类别ID的映射
# id_mapping = {original_id: new_id for new_id, original_id in enumerate(retained_classes)}
#
# # 设置数据集路径和目标目录路径
# data_splits = ['train', 'val']
# base_dir = r'D:\dataset\UATD_light_cutclas\tenclasses'
# output_base_dir = r'D:\dataset\UATD_light_cutclas\lessclasses'
#
# base_dir = os.path.abspath(base_dir)
# output_base_dir = os.path.abspath(output_base_dir)
# os.makedirs(output_base_dir, exist_ok=True)
#
# for split in data_splits:
#     image_dir = os.path.join(base_dir, 'images', split)
#     label_dir = os.path.join(base_dir, 'labels', split)
#
#     if not os.path.exists(image_dir) or not os.path.exists(label_dir):
#         print(f"Skipping {split} as it does not exist.")
#         continue
#
#     output_image_dir = os.path.join(output_base_dir, 'images', split)
#     output_label_dir = os.path.join(output_base_dir, 'labels', split)
#
#     os.makedirs(output_image_dir, exist_ok=True)
#     os.makedirs(output_label_dir, exist_ok=True)
#
#     # 获取所有标签文件
#     label_files = [f for f in os.listdir(label_dir) if f.endswith('.txt')]
#
#     for label_file in label_files:
#         label_path = os.path.join(label_dir, label_file)
#         image_path = os.path.join(image_dir, label_file.replace('.txt', '.jpg'))
#
#         with open(label_path, 'r') as f:
#             lines = f.readlines()
#
#         filtered_lines = []
#         for line in lines:
#             parts = line.strip().split()
#             class_id = int(parts[0])
#             if class_id in id_mapping:
#                 new_class_id = id_mapping[class_id]
#                 parts[0] = str(new_class_id)
#                 filtered_lines.append(" ".join(parts) + "\n")
#
#         if filtered_lines:
#             # 如果有保留的标签，写回新的文件
#             new_label_path = os.path.join(output_label_dir, label_file)
#             new_image_path = os.path.join(output_image_dir, label_file.replace('.txt', '.jpg'))
#
#             with open(new_label_path, 'w') as f:
#                 f.writelines(filtered_lines)
#
#             # 复制图像文件到新的目录
#             shutil.copy(image_path, new_image_path)
#         else:
#             # 如果没有保留的标签，跳过此文件
#             continue
#
# print("Dataset filtering and ID remapping completed.")

#
# import os
# import shutil
#
# # 定义基础目录和输出基础目录
# base_dir = r'D:\dataset\UATD_light_cutclas\tenclasses'  # 替换为您的数据集原始路径
# output_base_dir = r'D:\dataset\UATD_light_cutclas\lessclasses'  # 替换为您想要保存过滤后数据的路径
#
# # 确保输出目录存在，如果不存在则创建
# os.makedirs(output_base_dir, exist_ok=True)
# os.makedirs(os.path.join(output_base_dir, 'images'), exist_ok=True)
# os.makedirs(os.path.join(output_base_dir, 'labels'), exist_ok=True)
#
# # 为训练和验证集创建子目录
# for split in ['train', 'val']:
#     input_images_dir = os.path.join(base_dir, 'images', split)
#     input_labels_dir = os.path.join(base_dir, 'labels', split)
#
#     output_images_dir = os.path.join(output_base_dir, 'images', split)
#     output_labels_dir = os.path.join(output_base_dir, 'labels', split)
#
#     os.makedirs(output_images_dir, exist_ok=True)
#     os.makedirs(output_labels_dir, exist_ok=True)
#
#     # 遍历图像文件
#     for img_file in os.listdir(input_images_dir):
#         if img_file.lower().endswith(('.jpg', '.png', '.jpeg')):  # 检查图像扩展名
#             img_path = os.path.join(input_images_dir, img_file)
#
#             # 构造对应的标签文件名（假设与图像文件名相同，只是扩展名不同）
#             label_file = os.path.splitext(img_file)[0] + '.txt'
#             label_path = os.path.join(input_labels_dir, label_file)
#
#             # 检查标签文件是否存在
#             if os.path.isfile(label_path):
#                 with open(label_path, 'r') as f:
#                     labels = f.readlines()
#
#                 # 这里您可以添加逻辑来过滤标签，比如根据类别ID
#                 # 例如，只保留类别ID在retained_classes中的对象
#                 # retained_classes = [1, 2, 3]  # 您要保留的类别ID列表
#
#                 # 假设我们不需要过滤，直接复制文件和标签
#                 shutil.copy(img_path, output_images_dir)
#
#                 # 如果需要过滤标签内容，可以在这里处理
#                 # 否则，直接复制整个标签文件
#                 shutil.copy(label_path, output_labels_dir)
#
#                 # 如果您需要过滤标签内容并写入新文件，可以这样做：
#                 # filtered_labels = [...]  # 处理后的标签列表
#                 # with open(os.path.join(output_labels_dir, label_file), 'w') as f_out:
#                 #     f_out.writelines(filtered_labels)
#
#
# def process_file(input_file, output_file):
#     with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
#         for line in infile:
#             # 去除前后空白
#             line = line.strip()
#             if not line:
#                 continue  # 跳过空行
#
#             # 提取首个数字
#             first_number_str = ''
#             for char in line:
#                 if char.isdigit() or (char == '-' and not first_number_str):  # 支持负数
#                     first_number_str += char
#                 else:
#                     break
#
#             # 检查是否有有效数字
#             if not first_number_str:
#                 outfile.write(line + '\n')  # 无首数字，直接写入原行
#                 continue
#
#             first_number = int(first_number_str)
#
#             # 判断数字是否需要删除
#             if first_number in [0, 1, 2]:
#                 continue  # 删除该行
#
#             # 修改首个数字
#             modified_number = first_number - 3
#
#             # 替换首个数字并写入输出文件
#             modified_line = line.replace(first_number_str, str(modified_number), 1)
#             outfile.write(modified_line + '\n')
#
#
# # 使用示例
# input_file = r'D:\dataset\UATD_light_cutclas\00001.txt'  # 输入文件路径
# output_file = r'D:\dataset\UATD_light_cutclas\00001output.txt'  # 输出文件路径
# process_file(input_file, output_file)






#######################
##删去5， 6两类数据
#######################



import os


def process_file(input_file, output_file):
    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        for line in infile:
            # 去除前后空白
            line = line.strip()
            if not line:
                continue  # 跳过空行

            # 提取首个数字
            first_number_str = ''
            for char in line:
                if char.isdigit() or (char == '-' and not first_number_str):  # 支持负数
                    first_number_str += char
                else:
                    break

            # 检查是否有有效数字
            if not first_number_str:
                outfile.write(line + '\n')  # 无首数字，直接写入原行
                continue

            first_number = int(first_number_str)

            # 判断数字是否需要删除
            if first_number in [5, 6]:
                continue  # 删除该行

            # 如果数字为 8 或 9，将其减去 3
            if first_number in [7, 8, 9]:
                modified_number = first_number - 2
                modified_line = line.replace(first_number_str, str(modified_number), 1)
                outfile.write(modified_line + '\n')
            else:
                # 其他数字的行直接写入
                outfile.write(line + '\n')


def process_folder(input_folder, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)  # 如果输出文件夹不存在，则创建

    for root, _, files in os.walk(input_folder):
        for file in files:
            if file.endswith('.txt'):  # 仅处理 .txt 文件
                input_file = os.path.join(root, file)
                output_file = os.path.join(output_folder, file)
                print(f"Processing file: {input_file}")
                process_file(input_file, output_file)


# 使用示例
input_folder = r'D:\dataset\UATD_light_cutclas\val\label00'  # 输入文件夹路径
output_folder = r'D:\dataset\UATD_light_cutclas\val\labels'  # 输出文件夹路径
process_folder(input_folder, output_folder)



