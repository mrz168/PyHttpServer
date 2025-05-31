from django.db import models
import string
import random

class ShortURL(models.Model):
    original_url = models.URLField(max_length=2000)
    short_code = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @classmethod
    def create_short_url(cls, original_url):
        # 生成6位随机短码
        chars = string.ascii_letters + string.digits
        while True:
            short_code = ''.join(random.choice(chars) for _ in range(6))
            if not cls.objects.filter(short_code=short_code).exists():
                break
        return cls.objects.create(
            original_url=original_url,
            short_code=short_code
        )

    def get_short_url(self, request):
        return request.build_absolute_uri(f'/s/{self.short_code}/')

class File(models.Model):
    """用于admin注册的文件模型"""
    name = models.CharField(max_length=255)
    path = models.CharField(max_length=1000)
    size = models.BigIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = '文件'
        verbose_name_plural = '文件管理'

    def __str__(self):
        return self.name
