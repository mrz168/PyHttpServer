from django.core.management.base import BaseCommand
from file_manager.models import FileIndex
from django.conf import settings
import os
import datetime

class Command(BaseCommand):
    help = '全量重建文件索引表（FileIndex）以加速搜索'

    def handle(self, *args, **options):
        root = settings.FILE_ROOT
        self.stdout.write(self.style.WARNING(f'开始扫描目录: {root}'))
        FileIndex.objects.all().delete()
        count = 0
        for dirpath, dirnames, filenames in os.walk(root):
            rel_dir = os.path.relpath(dirpath, root)
            if rel_dir == '.':
                rel_dir = ''
            # 目录本身也可索引
            FileIndex.objects.create(
                path=rel_dir.replace('\\', '/'),
                name=os.path.basename(dirpath) or '/',
                size=0,
                mtime=datetime.datetime.fromtimestamp(os.path.getmtime(dirpath)),
                is_dir=True
            )
            count += 1
            for fname in filenames:
                fpath = os.path.join(dirpath, fname)
                rel_path = os.path.join(rel_dir, fname).replace('\\', '/')
                stat = os.stat(fpath)
                FileIndex.objects.create(
                    path=rel_path,
                    name=fname,
                    size=stat.st_size,
                    mtime=datetime.datetime.fromtimestamp(stat.st_mtime),
                    is_dir=False
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f'索引重建完成，共索引 {count} 个文件/目录。')) 