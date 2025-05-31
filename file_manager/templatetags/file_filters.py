from django import template

register = template.Library()

@register.filter
def after_storage(value):
    """返回file_storage之后的路径部分"""
    parts = value.split('file_storage/')
    return parts[-1] if len(parts) > 1 else value
