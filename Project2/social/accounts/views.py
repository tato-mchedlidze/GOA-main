import random
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .models import User
from .form import RegisterForm, LoginForm, ProfileForm


def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            code = ''.join(random.choice('0123456789') for i in range(6))
            request.session['verification_code'] = code
            request.session['user_info'] = form.cleaned_data
            send_mail('Verification Code', f'Your verification code is {code}', settings.EMAIL_HOST_USER, [form.cleaned_data['email']])
            return redirect('verification')
    else:
        form = RegisterForm()
    return render(request, 'register_form.html', {'register_form': form})


def verify_user(request):
    code = request.session.get('verification_code')
    user_info = request.session.get('user_info')
    if request.method == 'POST':
        user_input = request.POST.get('verification_code')
        if user_input == code and user_info:
            new_user = User.objects.create_user(
                username=user_info['username'],
                first_name=user_info['first_name'],
                last_name=user_info['last_name'],
                email=user_info['email'],
                age=user_info['age'],
                phone=user_info['phone'],
                password=user_info['password1']
            )
            del request.session['verification_code']
            del request.session['user_info']
            return redirect('login')
        return render(request, 'user_verification.html', {'error': 'Incorrect code'})
    return render(request, 'user_verification.html')


def login_user(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('profile')
    else:
        form = LoginForm(request)
    return render(request, 'login_form.html', {'login_form': form})


@login_required(login_url='login')
def profile(request):
    if request.method == 'POST' and request.FILES.get('avatar'):
        request.user.avatar = request.FILES['avatar']
        request.user.save()
        return redirect('profile')
    return render(request, 'my-profile.html', {'current_user': request.user})


@login_required(login_url='login')
def profile_edit(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'profile_edit.html', {'profile_form': form})


def user_details(request, id):
    other_user = get_object_or_404(User, id=id)
    return render(request, 'user_detail.html', {'other_user': other_user})


def logout_user(request):
    logout(request)
    return redirect('login')
