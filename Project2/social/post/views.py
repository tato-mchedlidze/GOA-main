from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .form import PostForm
from .models import Post, Comment


def post_list(request):
    posts = Post.objects.all().order_by('-id')
    return render(request, 'index.html', {'posts': posts, 'current_user': request.user})


@login_required(login_url='login')
def post_add(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'add_post.html', {'form': form})


@login_required(login_url='login')
def post_delete(request, id):
    post = get_object_or_404(Post, id=id)
    if post.user == request.user and request.method == 'POST':
        post.delete()
    return redirect('post_list')


@login_required(login_url='login')
def post_like(request, id):
    post = get_object_or_404(Post, id=id)
    if request.method == 'POST':
        if post.likes.filter(id=request.user.id).exists():
            post.likes.remove(request.user)
        else:
            post.likes.add(request.user)
    return redirect('post_list')


@login_required(login_url='login')
def post_comment(request, id):
    post = get_object_or_404(Post, id=id)
    if request.method == 'POST':
        user_comment = request.POST.get('comment', '').strip()
        if user_comment:
            Comment.objects.create(comment=user_comment, user=request.user, post=post)
    return redirect('post_list')
