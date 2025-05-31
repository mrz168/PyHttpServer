from django.contrib import admin
from django.urls import path
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.conf import settings
import os
from django.contrib import messages
from django.utils.html import format_html
from django.urls import reverse
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.csrf import csrf_exempt
from .models import File

@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    """文件管理后台"""
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('file_upload/', self.admin_site.admin_view(self.upload_view), name='file_upload'),
            path('file_delete/', self.admin_site.admin_view(self.delete_view), name='file_delete'),
            path('file_rename/', self.admin_site.admin_view(self.rename_view), name='file_rename'),
        ]
        return custom_urls + urls

    @staff_member_required
    def upload_view(self, request):
        """文件上传视图"""
        if request.method == 'POST':
            files = request.FILES.getlist('files')
            path = request.POST.get('path', settings.FILE_ROOT)
            
            for file in files:
                try:
                    file_path = os.path.join(path, file.name)
                    with open(file_path, 'wb+') as destination:
                        for chunk in file.chunks():
                            destination.write(chunk)
                    messages.success(request, f'文件 {file.name} 上传成功')
                except Exception as e:
                    messages.error(request, f'文件 {file.name} 上传失败: {str(e)}')
            
            return redirect(reverse('admin:file_upload'))
        
        return render(request, 'admin/file_upload.html', {
            'title': '上传文件',
            'opts': self.model._meta,
            'has_change_permission': self.has_change_permission(request)
        })

    @staff_member_required
    def delete_view(self, request):
        """文件删除视图"""
        if request.method == 'POST':
            file_paths = request.POST.getlist('file_paths')
            for file_path in file_paths:
                try:
                    if os.path.exists(file_path):
                        if os.path.isdir(file_path):
                            os.rmdir(file_path)
                        else:
                            os.remove(file_path)
                        messages.success(request, f'成功删除: {file_path}')
                    else:
                        messages.error(request, f'文件不存在: {file_path}')
                except Exception as e:
                    messages.error(request, f'删除失败 {file_path}: {str(e)}')
            
            return redirect(reverse('admin:file_delete'))
        
        return render(request, 'admin/file_delete.html', {
            'title': '删除文件',
            'opts': self.model._meta,
            'has_change_permission': self.has_change_permission(request)
        })

    @staff_member_required
    def rename_view(self, request):
        """文件重命名视图"""
        if request.method == 'POST':
            old_path = request.POST.get('old_path')
            new_name = request.POST.get('new_name')
            
            if not old_path or not new_name:
                messages.error(request, '请提供完整参数')
                return redirect(reverse('admin:file_rename'))
            
            try:
                dir_path = os.path.dirname(old_path)
                new_path = os.path.join(dir_path, new_name)
                
                if os.path.exists(new_path):
                    messages.error(request, '目标文件名已存在')
                else:
                    os.rename(old_path, new_path)
                    messages.success(request, f'重命名成功: {os.path.basename(old_path)} → {new_name}')
            except Exception as e:
                messages.error(request, f'重命名失败: {str(e)}')
            
            return redirect(reverse('admin:file_rename'))
        
        return render(request, 'admin/file_rename.html', {
            'title': '重命名文件',
            'opts': self.model._meta,
            'has_change_permission': self.has_change_permission(request)
        })

    def changelist_view(self, request, extra_context=None):
        """重写列表视图添加自定义按钮"""
        extra_context = extra_context or {}
        extra_context['file_root'] = settings.FILE_ROOT
        return super().changelist_view(request, extra_context=extra_context)

# 恢复默认admin标题设置
admin.site.site_header = '文件管理后台'
admin.site.site_title = '文件管理系统后台'
admin.site.index_title = '欢迎进入文件管理后台'
