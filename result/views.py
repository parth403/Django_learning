from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.

def home(request):
    return HttpResponse('Hello Django')

def myfunction(request):
    return HttpResponse("Hello, world. You're at the result index.")

def page(request,num=1):
    return HttpResponse(f'Page number : {num}')

def current_datetime(request):
    now=datetime.datetime.now()
    html='<html><body><i>It is now %s</i></html></body>' %now
    return HttpResponse(html)