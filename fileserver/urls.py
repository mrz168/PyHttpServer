"""
URL configuration for fileserver project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, re_path
from file_manager import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('preview/<path:file_path>', views.preview_file, name='preview'),
    path('download/<path:file_path>', views.download_file, name='download'),
    path('serve_pdf/<path:file_path>', views.serve_pdf, name='serve_pdf'),
    path('api/shorten/', views.shorten_url, name='shorten_url'),  # 生成短链，用于二维码
    path('s/<str:short_code>/', views.redirect_short_url, name='redirect_short_url'),  # 重定向短链到实现下载链接
    path('<path:file_path>', views.serve_resource, name='serve_resource'),
    
]
