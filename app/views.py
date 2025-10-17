from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.http import HttpResponse

def register_view(request):  # ✅ changed name: register_views → register_view
    if request.method == 'POST':  # ✅ corrected 'Post' → 'POST'
        username = request.POST['username']  # ✅ corrected request.Post → request.POST
        password = request.POST['password']
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists. Please choose another one.')
        else:
            User.objects.create_user(username=username, password=password)  # ✅ fixed: user.object.creat_user → User.objects.create_user
            return redirect('login')
    
    return render(request, 'register.html')  # ✅ Added return to show form on GET request

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials.')
    
    return render(request, 'login.html')

def home_view(request):
    return render(request, 'home.html')

def home(request):  # ✅ This is used in app/urls.py for root URL
    return HttpResponse("Welcome to the Home Page")
