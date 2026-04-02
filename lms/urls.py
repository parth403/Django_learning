from . import views
from django.urls import path
from .views import MyView,BookView,BookGetView

urlpatterns=[
    path('register/',views.registration,name='registration'),
    path('reg_succ/',views.reg_success,name='reg_succ'),
    path('login/',views.login,name='login'),
    path('demo_form/',views.demo,name='demo_form'),
    path('book/',MyView.as_view(),name='book_list'),
    path('book_view/',BookView.as_view()),
    path('book_detail/<int:pk>/',views.BookGetView.as_view()),
    path('book_create/',views.BookCreateView.as_view(),name='book_create'),
    path('book_update/<int:pk>/',views.BookUpdateView.as_view()),
    path('book_delete/<int:pk>/',views.BookDeleteView.as_view()),
    path('register_form/',views.RegisterView.as_view()),
]