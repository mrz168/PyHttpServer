# Flie Management System

基于Django的文件管理系统，提供文件浏览、预览、下载和短链接服务。

## 功能特性

### 文件管理

- 多级目录浏览与导航
- 文件/文件夹列表展示
- 文件大小、修改时间等元数据展示
- 面包屑导航快速定位
- 分页浏览支持大量文件

### 文件预览

- **图片预览**：支持PNG/JPG/GIF/BMP等格式
  - 缩略图展示
  - 原图查看
  - 幻灯片模式浏览
- **视频预览**：支持MP4/WebM/OGG格式
  - 内置播放器
  - 全屏播放
  - 倍速控制
- **音频预览**：支持MP3/WAV/OGG格式
  - 内置播放器
  - 进度控制
- **文档预览**：
  - PDF文档在线阅读
  - Office文档(DOC/DOCX/XLS/XLSX/PPT/PPTX)在线查看
  - 文本文件高亮显示

### 文件操作

- 文件下载（单文件/批量下载）
- 文件分享：
  - 生成下载链接
  - 创建二维码分享
  - 短链接生成服务
- 文件搜索：
  - 关键字搜索
  - 按类型筛选
  - 递归搜索子目录

### 系统特性

- **安全控制**：
  - 路径安全检查
  - 文件权限控制
  - 防路径遍历攻击
- **响应式设计**：
  - 适配PC/平板/手机
  - 暗黑/明亮主题
- **性能优化**：
  - 文件列表缓存
  - 懒加载预览
  - 异步处理大文件

### 管理功能

- 用户权限管理
- 文件访问日志
- 系统状态监控
- 存储空间统计

## 安装与部署

### 环境要求

- Python 3.13.2 (推荐)
- Django 5.2+
- 数据库(SQLite/MySQL/PostgreSQL)
- Node.js 16+ (可选，用于前端构建)

### 依赖说明

核心依赖及版本：

- `django-bootstrap5==25.1`: 前端UI框架
- `django-simpleui==2025.5.262`: 后台管理界面美化
- `qrcode==8.2`: 二维码生成
- `uvicorn==0.29.0`: ASGI服务器
- `Django==5.2.1`: Web框架
- `sqlparse==0.5.3`: SQL解析

### 开发环境安装

1. 克隆项目：

```bash
git clone https://gitcode.com/ibobcheung/PyHttpServer.git
cd PyHttpServer
```

2. 创建虚拟环境：

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate.ps1     # Windows PowerShell
```

3. 安装依赖：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

4. 初始化数据库：

```bash
python manage.py migrate
```

5. 创建管理员：

```bash
python manage.py createsuperuser
```

6. 运行开发服务器：

```bash
python manage.py runserver
```

### 生产环境部署

1. 安装Gunicorn：

```bash
pip install gunicorn
```

2. 配置Nginx示例：

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /path/to/your/staticfiles/;
    }
}
```

3. 启动服务：

```bash
gunicorn --workers 4 --bind 0.0.0.0:8000 fileserver.wsgi:application
```

### 性能优化建议

- 启用缓存：

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.memcached.MemcachedCache',
        'LOCATION': '127.0.0.1:11211',
    }
}
```

- 静态文件收集：

```bash
python manage.py collectstatic
```

- 启用Gzip压缩：

```python
MIDDLEWARE = [
    'django.middleware.gzip.GZipMiddleware',
    # ...
]
```

## 使用说明

### 文件浏览

访问`/`查看文件列表：

- 点击文件夹进入子目录
- 使用搜索框查找文件
- 分页浏览大量文件

### 文件操作

- 下载：点击文件下载按钮
- 预览：支持的文件类型会自动显示预览按钮
- 复制链接：点击复制图标获取文件下载链接
- 生成二维码：点击二维码图标生成下载二维码

### 短链接服务

POST请求`/api/shorten/`生成短链接：

```json
{
  "url": "http://example.com/download?path=file.pdf"
}
```

返回：

```json
{
  "shortUrl": "http://yoursite.com/s/abc123",
  "shortCode": "abc123"
}
```

访问`/s/短码`重定向到原始URL

## 开发指南

### 项目结构

```shell
fileserver/
├── file_manager/        # 文件管理应用
│   ├── file_handlers.py # 文件处理逻辑
│   ├── models.py        # 数据模型
│   ├── views.py         # 视图函数
│   └── ...
├── fileserver/          # 项目配置
├── static/              # 静态文件
├── templates/           # 模板文件
└── file_storage/        # 文件存储目录
```

### 配置选项

- `FILE_ROOT`: 文件存储根目录
- `FILE_PREVIEW_MAX_SIZE`: 预览文件大小限制(默认10MB)

## 贡献指南

欢迎提交Pull Request。提交前请确保：

1. 通过所有测试
2. 更新相关文档
3. 遵循代码风格指南

## 许可证

MIT License
