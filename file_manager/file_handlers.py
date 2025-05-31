import os
import datetime
from pathlib import Path

def get_file_info(path):
    """获取文件/目录信息"""
    def safe_is_dir(p):
        try: return p.is_dir()
        except PermissionError: return False

    item = Path(path)
    is_dir = safe_is_dir(item)
    
    # 处理路径显示，确保正确提取file_storage之后的部分
    full_path = str(item)
    # 标准化路径分隔符
    normalized_path = full_path.replace('\\', '/')
    # 查找file_storage位置
    storage_index = normalized_path.find('file_storage/')
    display_path = normalized_path[storage_index + len('file_storage/'):] if storage_index >= 0 else full_path
    
    return {
        'name': item.name,
        'path': full_path,
        'display_path': display_path,
        'is_dir': is_dir,
        'size': get_size(item) if not is_dir else get_folder_size(item),
        'mtime': datetime.datetime.fromtimestamp(item.stat().st_mtime)
    }

def get_size(file_path):
    """获取文件大小"""
    return file_path.stat().st_size

def get_folder_size(folder_path):
    """递归计算文件夹大小"""
    total = 0
    try:
        for entry in folder_path.rglob('*'):
            try:
                if entry.is_file():
                    total += entry.stat().st_size
            except (PermissionError, FileNotFoundError):
                continue
    except (PermissionError, FileNotFoundError):
        pass
    return total

def fuzzy_match(pattern, string):
    """模糊匹配算法"""
    pattern = pattern.lower()
    string = string.lower()
    if not pattern:
        return True
    if not string:
        return False
    if pattern[0] == string[0]:
        return fuzzy_match(pattern[1:], string[1:])
    return fuzzy_match(pattern, string[1:])

def list_files(path, search_query=None, recursive=True):
    """列出目录内容，默认启用递归搜索
    Args:
        path: 要列出的目录路径
        search_query: 搜索关键词
        recursive: 是否递归搜索子目录(默认True)
    """
    path_obj = Path(path)
    items = []
    
    # 收集文件列表
    if recursive and search_query:
        # 递归搜索时收集匹配的文件和目录
        for p in path_obj.rglob('*'):
            if p.exists():
                file_info = get_file_info(p)
                if fuzzy_match(search_query, file_info['name']):
                    items.append(file_info)
    else:
        # 非递归或没有搜索时收集所有文件和目录
        items = [get_file_info(p) for p in path_obj.iterdir() if p.exists()]
        if search_query:
            items = [i for i in items if fuzzy_match(search_query, i['name'])]
    
    # 排序：目录优先
    return sorted(items, key=lambda x: (not x['is_dir'], x['name']))