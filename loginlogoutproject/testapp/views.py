from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.


def register(request):
    if request.method == 'POST':
        username=request.POST['username']
        passwor1=request.POST['password1']
        password2=request.POST['password2']

        if passwor1 != password2:
            messages.error(request, "passwords do not match")
            return redirect('register')


        if User.objects.filter(username=username).exists():
            messages.error(request,"username already exists")
            return redirect ('register')

        User.objects.create_user(username=username, password=passwor1)
        messages.success(request, "Account created successfully")
        return redirect('login')
        
    return render(request, 'testapp/register.html')



def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password= request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username and password")
    return render(request, 'testapp/login.html')


def user_logout(request):
    logout(request) 
    return redirect('login')


@login_required
def home(request):
    return render(request, 'testapp/home.html')