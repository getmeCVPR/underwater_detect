#########################
###遍历文件夹，对文件夹里的文件名添加前缀
#########################

import os

def prepend_to_filenames(directory, prefix):
    # 遍历目录中的所有文件和子目录
    for filename in os.listdir(directory):
        # 构建文件的完整路径
        file_path = os.path.join(directory, filename)

        # 检查是否是文件（而不是目录）
        if os.path.isfile(file_path):
            # 构建新的文件名和路径
            new_filename = prefix + filename
            new_file_path = os.path.join(directory, new_filename)

            # 检查新文件名是否已存在，避免覆盖
            if not os.path.exists(new_file_path):
                # 重命名文件
                os.rename(file_path, new_file_path)
                print(f"Renamed: {file_path} -> {new_file_path}")
            else:
                print(f"Skipped: {file_path} (new name '{new_filename}' already exists)")

            # 使用示例


directory_path = r'D:\dataset\URPC2022\2022声学感知 A榜测试集 (1)\2022声学感知 A榜测试集\label'  # 替换为你的文件夹路径
prefix = 'prefix_'  # 替换为你想添加到文件名前的字符或字符串
prepend_to_filenames(directory_path, prefix)