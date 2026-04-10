from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required,permission_required
from django.contrib import messages
from lms.forms import Registration,LoginForm,Demo_form,BookUpdate,BookDelete,BookCreate
from django.http import HttpResponseRedirect, HttpResponse
from django.views.generic import View,TemplateView,ListView,DetailView,FormView
from django.views.generic.edit import CreateView,UpdateView,DeleteView,FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import *
import logging
# Create your views here.

def home(request):
    logger=logging.getLogger(__name__)
    logger.error('This is a debug message')
    return HttpResponse('Welcome to Library Management System')

def registration(request):
    if request.method=='POST':
        form=Registration(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            form=Registration()
            return redirect('reg_succ')
    else:
        form=Registration()
    return render(request,'students/registration.html',{'form':form})

def reg_success(request):
    return render(request,'students/success.html')

# def login(request):
#     frm=Login(initial={'email':'parth@gmail.com'})
#     return render(request,'students/login.html',{'form':frm})

def demo(request):
    fm=Demo_form()
    return render(request,'students/demo_form.html',{'form':fm})

# To render all books in template----------------------------------------------
@login_required
def book_list(request):
    books=Book.objects.select_related('author').prefetch_related('categories').all()
    context={
        'books':books,
        'title':'List of all books'
    }
    return render(request,'students/all_book_list.html',context)

# Class Based Views ------------------------------------------------------------


class LoginView(FormView):
    template_name='students/login.html'
    form_class=LoginForm
    
    def post(self,request,*args,**kwargs):
        form=self.get_form()
        if form.is_valid():
            username=form.cleaned_data.get('username')
            password=form.cleaned_data.get('password')
            user=authenticate(request,username=username,password=password)
            if user is not None:
                login(request,user)
                messages.success(request,'Logged in successfully')
                if user:
                    return redirect('all_book_list')
                else:
                    return redirect('login')
            else:
                messages.error(request,'Invalid username or password')
        return self.form_invalid(form)

class LogoutView(View):
    def get(self,request,*args,**kwargs):
        logout(request)
        messages.success(request,'Logged out successfully')
        return redirect('book_login')

# TemplateView Example

class MyView(TemplateView): #class based view
    template_name='students/book_list.html'
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['books']=Book.objects.all()
        return context
    
# BookView Example
class BookView(ListView):
    model=Book
    template_name='students/book_list.html'
    context_object_name='books'
    paginate_by=10

    def get_queryset(self):
        queryset=super().get_queryset()
        queryset=queryset.filter(available_copies__gt=0)
        return queryset
    
# DetailView Example
 
class BookGetView(DetailView):
    model=Book
    template_name='students/book_details.html'
    context_object_name='books'

class RegisterView(FormView):
    template_name='students/registration.html'
    form_class=Registration
    success_url='/reg_succ/'

    def form_valid(self,form):
        print(form.cleaned_data)
        return super().form_valid(form)

class BookCreateView(LoginRequiredMixin,CreateView):
    model=Book
    form_class=BookCreate
    template_name='students/book_form.html'
    success_url='/all_book_list/'
    login_url='/book_login/'

class BookUpdateView(LoginRequiredMixin,UpdateView):
    model=Book
    form_class=BookUpdate
    template_name='students/book_update.html'
    success_url='/all_book_list/'
    login_url='/book_login/'

class BookDeleteView(LoginRequiredMixin,DeleteView):
    model=Book
    form_class=BookDelete
    template_name='students/book_delete.html'
    success_url='/all_book_list/'
    login_url='/book_login/'

def test(request):
    return render(request, 'students/test.html')

def websocket_test(request):
    """Render the WebSocket test page"""
    return render(request, 'websocket_test.html')