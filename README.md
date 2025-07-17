# Django 文件管理系统

基于 Django 的现代化文件管理系统，支持多级目录浏览、文件上传、在线预览、下载、短链分享、二维码扫码下载、后台多级目录管理等功能。适用于企业、团队或个人的文件共享与管理场景。

![首页示例](image.png)

---

## 主要功能

### 1. 文件浏览与多级目录管理
- 支持多级目录递归浏览与导航
- 文件/文件夹列表展示，显示文件大小、修改时间等元数据
- 面包屑导航，快速定位任意目录
- 支持分页浏览大量文件

### 2. 文件上传与后台管理
- 支持通过 Django Admin 后台上传文件到任意多级目录
- 可选择/新建上传目录，自动创建多级目录
- 自动填充文件名，支持中文路径
- 后台支持文件重命名、删除、目录管理等操作

### 3. 文件预览与下载
- 图片、音频、视频、PDF 支持在线预览
- Office 文件（Word/Excel/PPT）支持下载提示
- 所有文件均可一键下载，支持大文件断点续传（依赖前端实现）

### 4. 文件分享与短链/二维码
- 一键生成文件短链，支持扫码二维码直接下载
- 短链支持外部直链和本地直链，扫码即跳转
- 短链自动兼容有无斜杠

### 5. 文件搜索与筛选
- 支持关键字搜索、类型筛选、递归子目录搜索
- 支持按名称、修改时间排序

### 6. 安全与权限
- 路径安全校验，防止目录遍历攻击
- 支持后台权限管理（基于 Django Admin）

### 7. 其它特性
- 响应式设计，适配 PC/平板/手机
- 支持中英文路径和文件名
- 支持缓存优化、异步处理大文件

---

## 安装与部署

### 环境要求

- Python 3.8+
- Django 5.2+
- 数据库：SQLite（默认）、MySQL、PostgreSQL 均可
- Node.js 16+（可选，仅用于前端构建）
- 推荐操作系统：Windows/Linux/Mac

### 安装步骤

1. **克隆项目**
   ```bash
   git clone https://gitcode.com/ibobcheung/PyHttpServer.git
   cd PyHttpServer

   # 创建虚拟环境
   python -m venv .venv

   # 激活虚拟环境
   .venv\script\active
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/
   ```

3. **初始化数据库**
   ```bash
   python manage.py migrate
   ```

4. **创建超级用户**
   ```bash
   python manage.py createsuperuser
   ```

5. **启动服务**
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

6. **访问后台**
   - 文件管理前台：http://localhost:8000/
   - 管理后台：http://localhost:8000/admin/


## Windows系统部署

### 1. 安装nginx

使用项目`nginx\nginx.conf`文件覆盖nginx的配置文件

### 2. 安装 waitress

```
pip install waitress
```

### 3. 修改setting_pro.py后覆盖setting.py

### 4. 将项目代码放在`nginx\html`目录

比如：D:\DevEnv\nginx-1.25.4\html\PyHttpServer

### 5. 点击 `start_nginx_app.bat` 启动项目

### 主要依赖

- Django
- django-bootstrap5
- django-simpleui
- qrcode
- uvicorn
- sqlparse

---

## 使用说明

### 文件上传与管理

- 登录后台 `/admin/`，在“文件上传”模块可上传文件，选择或新建多级目录。
- 支持批量上传、重命名、删除、目录独立创建等操作。

### 文件浏览与预览

- 前台首页即为文件浏览器，支持多级目录切换、文件搜索、分页等。
- 支持图片、音视频、PDF 在线预览，Office 文件可下载本地打开。

### 文件分享与二维码

- 每个文件右侧有“二维码”按钮，点击可生成短链二维码，扫码即可下载。
- 短链接口：`/api/shorten/`，扫码跳转接口：`/s/<short_code>/`

### 目录管理

- 后台支持目录独立创建、递归展示所有多级目录，支持 AJAX 实时刷新。

---

## 项目结构

```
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

---

## 常见问题

- **扫码短链二维码提示资源不存在？**
  - 请确保短链路由 `/s/<short_code>/` 在 `urls.py` 中优先于 catch-all 路由，且支持结尾斜杠。
  - 生成短链时请使用实际可访问的主机名/IP，不要用 `localhost`。
  - 手机扫码需与服务器在同一局域网，或服务器已开放公网访问。

- **上传文件时目录选择无效？**
  - 请确保已正确填写多级目录路径，支持自动创建。

- **预览/下载异常？**
  - 检查文件是否真实存在，路径是否正确，服务器是否有权限访问。

---

## 贡献与许可

欢迎提交 Pull Request，贡献代码或建议。  
本项目采用 MIT License 开源。

---

如需详细定制或有其它问题，请查阅源码或联系维护者。
