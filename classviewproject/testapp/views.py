from django.shortcuts import render

from django.views import View
from django.http import HttpResponse
from testapp.form import ClassForm



# Create your views here.

class Simpleclassview(View):
    def get(self, request):
        return HttpResponse("hello , world  You're at the views page")



class Templateview(View):
    def get(self, request):
        return render(request, 'testapp/result.html')



class PostForm(View):
    def get(self, request):
        fm=ClassForm()
        return render(request, 'testapp/register.html', {'form':fm})

    def post(self, request):
        fm=ClassForm(request.POST)
        if fm.is_valid():
            print("name:", fm)
        return HttpResponse("done")    

