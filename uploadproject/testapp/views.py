
from django.shortcuts import render
from testapp.form import ImageForm
from testapp.models import Image

def upload(request):
    if request.method == "POST":
        form = ImageForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

    form = ImageForm()
    image = Image.objects.all()

    return render(request, 'testapp/uploadimg.html', {
        'image': image,
        'form': form
    })
