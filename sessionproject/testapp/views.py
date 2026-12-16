from django.shortcuts import render

# Create your views here.

def sets(request):
    return render(request, 'testapp/setsession.html')


def gets(request):
    return render(request, 'testapp/getsession.html')

def dels(request):
    return render(request, 'testapp/delsession.html')