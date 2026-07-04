from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q

from .models import Profile, Post, Comment, Like, Follow
from .forms import RegisterForm, PostForm, CommentForm, ProfileForm


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created! Welcome to the community.')
            return redirect('feed')
    else:
        form = RegisterForm()
    return render(request, 'social/register.html', {'form': form})


@login_required
def feed(request):
    """Shows posts from the user and everyone they follow (falls back to all posts)."""
    following_ids = Follow.objects.filter(follower=request.user).values_list('following_id', flat=True)
    posts = Post.objects.filter(Q(user=request.user) | Q(user_id__in=following_ids)).select_related('user', 'user__profile')

    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            messages.success(request, 'Post published!')
            return redirect('feed')
    else:
        form = PostForm()

    liked_post_ids = set(Like.objects.filter(user=request.user).values_list('post_id', flat=True))
    comment_form = CommentForm()

    return render(request, 'social/feed.html', {
        'posts': posts,
        'form': form,
        'comment_form': comment_form,
        'liked_post_ids': liked_post_ids,
    })


@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
    return redirect(request.META.get('HTTP_REFERER', 'feed'))


@login_required
def toggle_like(request, pk):
    """AJAX endpoint: likes/unlikes a post and returns the new count as JSON."""
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
        liked = False
    else:
        liked = True
    return JsonResponse({'liked': liked, 'likes_count': post.likes_count()})


@login_required
def toggle_follow(request, username):
    """AJAX endpoint: follows/unfollows a user and returns the new state as JSON."""
    target = get_object_or_404(User, username=username)
    if target == request.user:
        return JsonResponse({'error': "You can't follow yourself."}, status=400)

    follow, created = Follow.objects.get_or_create(follower=request.user, following=target)
    if not created:
        follow.delete()
        following = False
    else:
        following = True
    profile = Profile.objects.get_or_create(user=target)[0]
    return JsonResponse({'following': following, 'followers_count': profile.followers_count()})


@login_required
def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile, _ = Profile.objects.get_or_create(user=profile_user)
    posts = Post.objects.filter(user=profile_user)
    is_following = Follow.objects.filter(follower=request.user, following=profile_user).exists()
    liked_post_ids = set(Like.objects.filter(user=request.user).values_list('post_id', flat=True))
    comment_form = CommentForm()

    return render(request, 'social/profile.html', {
        'profile_user': profile_user,
        'profile': profile,
        'posts': posts,
        'is_following': is_following,
        'liked_post_ids': liked_post_ids,
        'comment_form': comment_form,
        'is_own_profile': profile_user == request.user,
    })


@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'social/edit_profile.html', {'form': form})


@login_required
def discover(request):
    """A simple list of all other users to help people find accounts to follow."""
    users = User.objects.exclude(pk=request.user.pk)
    following_ids = set(Follow.objects.filter(follower=request.user).values_list('following_id', flat=True))
    return render(request, 'social/discover.html', {'users': users, 'following_ids': following_ids})
