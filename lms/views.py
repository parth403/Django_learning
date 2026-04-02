from django.shortcuts import render,redirect
from lms.forms import Registration,Login,Demo_form
from django.http import HttpResponseRedirect, HttpResponse
from django.views.generic import View,TemplateView,ListView,DetailView
from django.views.generic.edit import CreateView,UpdateView,DeleteView,FormView
from .models import *
# Create your views here.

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

def login(request):
    frm=Login(initial={'email':'parth@gmail.com'})
    return render(request,'students/login.html',{'form':frm})

def demo(request):
    fm=Demo_form()
    return render(request,'students/demo_form.html',{'form':fm})

# Class Based Views ------------------------------------------------------------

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
    paginate_by=5

    def get_queryset(self):
        queryset=super().get_queryset()
        queryset=queryset.filter(available_copies__gt=5)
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

class BookCreateView(CreateView):
    model=Book
    fields=['title','isbn','published_date','pages','author','categories','available_copies']
    template_name='students/book_form.html'
    success_url='/book/'

class BookUpdateView(UpdateView):
    model=Book
    fields=['title','isbn','published_date','pages','author','categories','available_copies']
    template_name='students/book_form.html'
    success_url='/book/'

class BookDeleteView(DeleteView):
    model=Book
    template_name='students/book_delete.html'
    success_url='/book/'