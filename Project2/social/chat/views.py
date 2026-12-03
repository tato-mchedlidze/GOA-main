from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils import timezone
from datetime import timedelta
from .models import Message
from accounts.models import User


@login_required(login_url='login')
def global_chat(request):
    if request.method == 'POST':
        text = request.POST.get('message', '').strip()
        if text and len(text) <= 300:
            Message.objects.create(user=request.user, text=text)
        return redirect('global_chat')

    messages = Message.objects.all().order_by('created_at')
    active_time = timezone.now() - timedelta(minutes=5)
    active_users = User.objects.filter(chat_messages__created_at__gte=active_time).distinct().count()
    return render(request, 'global_chat.html', {'messages': messages, 'active_users': active_users})
