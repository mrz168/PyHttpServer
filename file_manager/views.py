from django.shortcuts import render, HttpResponse, redirect
from django.conf import settings
from django.http import FileResponse, JsonResponse
from .file_handlers import list_files
from .models import ShortURL
import os
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def shorten_url(request):
    """生成短链接API"""
    if request.method == 'POST':
        try:
            # 从POST数据或JSON中获取URL
            original_url = request.POST.get('url') or request.GET.get('url')
            if not original_url:
                # 尝试从JSON body中获取
                import json
                try:
                    data = json.loads(request.body)
                    original_url = data.get('url')
                except:
                    pass
                
                if not original_url:
                    return JsonResponse({'error': 'URL不能为空'}, status=400)

            # 验证URL格式
            if not original_url.startswith(('http://', 'https://')):
                original_url = 'http://' + original_url

            # 创建短链接
            short_url = ShortURL.create_short_url(original_url)
            return JsonResponse({
                'shortUrl': short_url.get_short_url(request),
                'shortCode': short_url.short_code
            })
        except Exception as e:
            import traceback
            traceback.print_exc()
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': '只支持POST请求'}, status=405)

def redirect_short_url(request, short_code):
    """短链接重定向"""
    try:
        short_url = ShortURL.objects.get(short_code=short_code)
        return redirect(short_url.original_url)
    except ShortURL.DoesNotExist:
        return HttpResponse('短链接不存在', status=404)
from django.core.paginator import Paginator

def index(request):
    # 安全路径处理
    base_path = settings.FILE_ROOT
    current_path = request.GET.get('path', base_path)
    
    # 防止路径越界
    if not os.path.abspath(current_path).startswith(os.path.abspath(base_path)):
        current_path = base_path

    # 获取文件列表 (默认启用递归搜索)
    recursive = request.GET.get('recursive', 'true').lower() == 'true'
    files = list_files(current_path, request.GET.get('q'), recursive)
    
    # 分页处理
    paginator = Paginator(files, 10)  # 每页10条
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # 生成面包屑导航数据
    breadcrumbs = []
    rel_path = os.path.relpath(current_path, base_path)
    
    print(f"Base path: {base_path}")  # 调试日志
    print(f"Current path: {current_path}")  # 调试日志
    print(f"Relative path: {rel_path}")  # 调试日志
    
    if rel_path != '.':
        parts = rel_path.split(os.sep)
        accumulated_path = base_path
        for i, part in enumerate(parts):
            # 构建完整路径
            accumulated_path = os.path.join(accumulated_path, part)
            # 获取相对于base_path的路径
            rel_to_base = os.path.relpath(accumulated_path, base_path)
            from urllib.parse import quote
            # 确保路径不以斜杠开头
            if rel_to_base.startswith(os.sep):
                rel_to_base = rel_to_base[1:]
            breadcrumbs.append({
                'name': part,
                'url': f"?path={quote(rel_to_base)}"
            })
            print(f"Breadcrumb {i}: {part} -> Path: {accumulated_path} -> Rel: {rel_to_base} -> URL: ?path={quote(rel_to_base)}")  # 详细调试日志
    
    return render(request, 'file_manager/index.html', {
        'files': page_obj.object_list,  # 使用分页后的数据
        'page_obj': page_obj,  # 传递分页对象
        'current_path': current_path,
        'root_path': base_path,
        'breadcrumbs': breadcrumbs
    })

def preview_file(request):
    """文件预览视图"""
    file_path = request.GET.get('path', '')
    try:
        # 处理URL编码的路径
        from urllib.parse import unquote
        decoded_path = unquote(file_path)
        full_path = os.path.abspath(os.path.join(settings.FILE_ROOT, decoded_path))
        
        # 调试日志
        print(f"Preview request - File path: {file_path}")
        print(f"Decoded path: {decoded_path}")
        print(f"Full path: {full_path}")
        
        # 规范化路径并验证安全性
        full_path = os.path.normpath(full_path)
        if not full_path.startswith(os.path.normpath(settings.FILE_ROOT)):
            return HttpResponse("Invalid file path", status=400)
            
        # 安全校验
        if not os.path.exists(full_path) or os.path.isdir(full_path):
            return HttpResponse(f"File not found at: {full_path}", status=404)
    except Exception as e:
        print(f"Error in preview_file: {str(e)}")
        return HttpResponse("Internal server error", status=500)
    
    # 获取文件类型
    ext = os.path.splitext(full_path)[1].lower()
    
    # 图片预览
    if ext in ('.png', '.jpg', '.jpeg', '.gif', '.bmp'):
        return render(request, 'file_manager/preview_image.html', {
            'file_path': file_path,
            'file_name': os.path.basename(file_path)
        })
    
    # 视频预览
    elif ext in ('.mp4', '.webm', '.ogg'):
        return render(request, 'file_manager/preview_video.html', {
            'file_path': file_path,
            'file_name': os.path.basename(file_path)
        })
    
    # 音频预览
    elif ext in ('.mp3', '.wav', '.ogg'):
        return render(request, 'file_manager/preview_audio.html', {
            'file_path': file_path,
            'file_name': os.path.basename(file_path)
        })
    
    # PDF文件预览 (使用iframe)
    elif ext == '.pdf':
        return render(request, 'file_manager/preview_pdf.html', {
            'file_path': file_path,
            'file_name': os.path.basename(file_path)
        })
    
    # 其他Office文档预览 (使用浏览器内置功能)
    elif ext in ('.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx'):
        return render(request, 'file_manager/preview_office.html', {
            'file_path': file_path,
            'file_name': os.path.basename(file_path)
        })
    
    return HttpResponse("Preview not supported for this file type", status=400)

def serve_pdf(request):
    """PDF文件服务视图"""
    file_path = request.GET.get('path', '')
    try:
        # 处理URL编码的路径
        from urllib.parse import unquote
        decoded_path = unquote(file_path)
        full_path = os.path.abspath(os.path.join(settings.FILE_ROOT, decoded_path))
        
        # 安全校验
        full_path = os.path.normpath(full_path)
        if not full_path.startswith(os.path.normpath(settings.FILE_ROOT)):
            return HttpResponse("Invalid file path", status=400)
            
        if not os.path.exists(full_path) or os.path.isdir(full_path):
            return HttpResponse("File not found", status=404)
            
        # 设置PDF内容类型
        response = FileResponse(open(full_path, 'rb'))
        response['Content-Type'] = 'application/pdf'
        response['Content-Disposition'] = f'inline; filename="{os.path.basename(full_path)}"'
        return response
    except Exception as e:
        return HttpResponse(str(e), status=500)

def download_file(request):
    """文件下载视图"""
    file_path = request.GET.get('path', '')
    full_path = os.path.join(settings.FILE_ROOT, file_path)
    
    # 安全校验
    if not os.path.exists(full_path) or os.path.isdir(full_path):
        return HttpResponse("File not found", status=404)
    
    return FileResponse(open(full_path, 'rb'))