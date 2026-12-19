from django.shortcuts import render, redirect
from testapp import models
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# AUTHENTICATION VIEWS
def login_view(request):
    if request.user.is_authenticated:
        return redirect('stdinfo')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('stdinfo')
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('login')

    return render(request, 'testapp/login.html')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('stdinfo')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password1']
        confirm_password = request.POST['password2']

        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        user.save()
        messages.success(request, 'Account created successfully! Please log in.')
        return redirect('login')

    return render(request, 'testapp/register.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')


# STUDENT CRUD VIEWS (Protected by login)
@login_required(login_url='login')
def stdinfo(request):
    Student = models.Student.objects.all()
    return render(
        request,
        "testapp/studentinfo.html",
        {"Student": Student}
    )


@login_required(login_url='login')
def addstudent(request):
    if request.method == "POST":
        rno = request.POST.get('rno')
        name = request.POST.get('name')
        per = request.POST.get('per')

        models.Student.objects.create(
            rno=rno,
            name=name,
            per=per
        )

        return redirect('stdinfo')

    return render(request, 'testapp/addstudent.html')


@login_required(login_url='login')
def updatestudent(request, id):
    student = models.Student.objects.get(id=id)

    if request.method == "POST":
        student.rno = request.POST.get('rno')
        student.name = request.POST.get('name')
        student.per = request.POST.get('per')

        student.save()

        return redirect('stdinfo')

    return render(
        request,
        'testapp/updatestudent.html',
        {'student': student}
    )


@login_required(login_url='login')
def deletestudent(request, id):
    student = models.Student.objects.get(id=id)

    if request.method == "POST":
        student.delete()
        return redirect('stdinfo')

    return render(
        request,
        'testapp/deletestudent.html',
        {'student': student}
    )