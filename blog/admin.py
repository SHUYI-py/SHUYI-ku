from django.contrib import admin
from .models import BlogPost

class BlogPostAdmin(admin.ModelAdmin):
    # 列表页显示字段
    list_display = ('title', 'created_at', 'updated_at')
    
    # 可点击的字段链接
    list_display_links = ('title',)
    
    # 可搜索的字段
    search_fields = ('title', 'content')
    
    # 过滤器
    list_filter = ('created_at', 'updated_at')
    
    # 每页显示数量
    list_per_page = 20
    
    # 排序
    ordering = ('-created_at',)
    
    # 快速编辑功能（移除title，因为它已经是链接字段）
    # list_editable = ('title',)
    
    # 日期层次导航
    date_hierarchy = 'created_at'
    
    # 字段分组显示
    fieldsets = [
        ('基本信息', {
            'fields': ['title', 'content']
        }),
        ('时间信息', {
            'fields': ['created_at', 'updated_at'],
            'classes': ['collapse']
        })
    ]
    
    # 只读字段
    readonly_fields = ('created_at', 'updated_at')
    
    # 自定义操作
    actions = ['make_published']
    
    def make_published(self, request, queryset):
        """自定义操作：标记选中的文章"""
        count = queryset.count()
        self.message_user(request, f'成功标记了 {count} 篇文章')
    make_published.short_description = "标记选中的文章"

# 注册模型到管理后台
admin.site.register(BlogPost, BlogPostAdmin)
