# from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def show(request):
    return HttpResponse("Welcome to Django")


def display(request):
    return HttpResponse("<center><h1>Azhar Pathan</h1></center>")


def name(requst):
    return HttpResponse("<h1><center><font color:'red'>Fortune cloud</font></center></h1>")