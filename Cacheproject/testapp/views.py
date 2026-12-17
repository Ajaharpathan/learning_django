from django.shortcuts import render
from testapp import views

# Create your views here.


def course(request):
    return render(request, 'testapp/details.html')
