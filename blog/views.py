from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import DocumentForm,ImageForm
from .models import Image1
# Create your views here.

def PageNum(request,num=1):
    return HttpResponse(f'Page Numbers:{num}')

def upload_file(request):
    if request.method=='POST':
        form=DocumentForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return render(request,'success.html')
    else:
        form=DocumentForm()
    return render(request,'upload.html',{'form':form})

def redirect_view(request):
    return redirect('uploadFile')

def upload_image(request):
    if request.method=='POST':
        form=ImageForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            images=Image1.objects.all()
            return render(request,'success.html',{'Image1':images})
    else:
        form=ImageForm()
    return render(request,'upload.html',{'form':form})