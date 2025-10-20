from django.core.management.base import BaseCommand
from blog.models import BlogPost
from django.utils import timezone

class Command(BaseCommand):
    help = '创建示例博客数据'
    
    def handle(self, *args, **options):
        # 删除现有数据
        BlogPost.objects.all().delete()
        
        # 创建示例博客文章
        sample_posts = [
            {
                'title': '欢迎来到我的博客',
                'content': '这是我的第一篇博客文章。在这里我将分享我的技术心得、生活感悟和学习经验。感谢您的访问！'
            },
            {
                'title': 'Django开发入门指南',
                'content': 'Django是一个强大的Python Web框架，它提供了完整的MVC架构和丰富的功能。本文将介绍Django的基本概念和开发流程。'
            },
            {
                'title': '前端技术发展趋势',
                'content': '随着Web技术的不断发展，前端开发也在不断演进。React、Vue、Angular等框架的出现极大地提升了开发效率和用户体验。'
            }
        ]
        
        for post_data in sample_posts:
            post = BlogPost.objects.create(
                title=post_data['title'],
                content=post_data['content']
            )
            self.stdout.write(
                self.style.SUCCESS(f'成功创建博客文章: {post.title}')
            )
        
        self.stdout.write(
            self.style.SUCCESS('示例数据创建完成！')
        )