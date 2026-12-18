from django.shortcuts import render


# Create your views here.

def sets(request):
    request.session['lname']='pathan'
    return render(request, 'testapp/setsession.html')


def gets(request):
    data=request.session['lname']
    return render(request, 'testapp/getsession.html', {'data':data})

def dels(request):
    if 'lname' in request.session:
        del request.session['lname']
    return render(request, 'testapp/delsession.html')