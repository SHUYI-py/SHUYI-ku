from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib import messages
from .models import BlogPost
from .forms import BlogPostForm

def blog_list(request):
    """博客列表视图"""
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'blog/blog_list.html', {'posts': posts})

def blog_detail(request, post_id):
    """博客详情视图"""
    post = get_object_or_404(BlogPost, id=post_id)
    return render(request, 'blog/blog_detail.html', {'post': post})

def home(request):
    """首页视图"""
    return render(request, 'blog/home.html')

def api_blog_list(request):
    """博客列表API（保留JSON格式）"""
    posts = BlogPost.objects.all().order_by('-created_at')
    
    data = {
        'posts': [
            {
                'id': post.id,
                'title': post.title,
                'content': post.content[:100] + '...' if len(post.content) > 100 else post.content,
                'created_at': post.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                'updated_at': post.updated_at.strftime('%Y-%m-%d %H:%M:%S')
            }
            for post in posts
        ]
    }
    return JsonResponse(data)

def api_blog_detail(request, post_id):
    """博客详情API（保留JSON格式）"""
    post = get_object_or_404(BlogPost, id=post_id)
    
    data = {
        'id': post.id,
        'title': post.title,
        'content': post.content,
        'created_at': post.created_at.strftime('%Y-%m-%d %H:%M:%S'),
        'updated_at': post.updated_at.strftime('%Y-%m-%d %H:%M:%S')
    }
    return JsonResponse(data)

def blog_edit(request, post_id):
    """编辑博客文章"""
    post = get_object_or_404(BlogPost, id=post_id)
    
    if request.method == 'POST':
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, '文章更新成功！')
            return redirect('blog_detail', post_id=post.id)
    else:
        form = BlogPostForm(instance=post)
    
    return render(request, 'blog/blog_edit.html', {
        'form': form,
        'post': post
    })

def blog_delete(request, post_id):
    """删除博客文章"""
    post = get_object_or_404(BlogPost, id=post_id)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, '文章删除成功！')
        return redirect('blog_list')
    
    return render(request, 'blog/blog_delete.html', {'post': post})

def blog_create(request):
    """创建新博客文章"""
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save()
            messages.success(request, '文章创建成功！')
            return redirect('blog_detail', post_id=post.id)
    else:
        form = BlogPostForm()
    
    return render(request, 'blog/blog_edit.html', {'form': form})
