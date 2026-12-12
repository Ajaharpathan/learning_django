# from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def firstview(request):
    return HttpResponse("<h1> This is firstView </h1>")


def secondview(request):
    return HttpResponse("<h1> This is second view </h1>")